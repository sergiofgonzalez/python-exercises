"""Illustrates the difference between split and rsplit."""

data_str = """
This is line 1
This is line 2
This is line 3
This is line 4
This is line 5
""".strip()


def main() -> None:
    """Application entry point."""
    # 1. Obtain a list of the lines using split(), which starts splitting from
    # the beginninng of the string
    lines = data_str.split("\n")
    print(lines)
    assert lines == [
        "This is line 1",
        "This is line 2",
        "This is line 3",
        "This is line 4",
        "This is line 5",
    ]
    print("-" * 35)

    # 2. Obtain the list in which the first three elems are the first three
    # lines, and the fourth element is the remaining string
    first_three_elems = data_str.split("\n", maxsplit=3)
    assert first_three_elems == [
        "This is line 1",
        "This is line 2",
        "This is line 3",
        "This is line 4\nThis is line 5",
    ]
    print("-" * 35)

    # 3. Obtain a list with each of the lines using rplit(), which starts the
    # splitting from the end of the string.
    lines = data_str.rsplit("\n")
    assert lines == [
        "This is line 1",
        "This is line 2",
        "This is line 3",
        "This is line 4",
        "This is line 5",
    ]
    print("-" * 35)

    # 4. Use rsplit() to obtain a list in which the first element is the
    # concatenation of the first two lines, and the rest are the corresponding
    # third, fourth, and fifth lines.
    last_three_lines = data_str.rsplit("\n", maxsplit=3)
    assert last_three_lines == [
        "This is line 1\nThis is line 2",
        "This is line 3",
        "This is line 4",
        "This is line 5",
    ]
    print("=" * 50)


if __name__ == "__main__":
    main()
