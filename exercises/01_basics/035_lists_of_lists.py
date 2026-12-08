"""Illustrates how to work with lists of lists."""


def main() -> None:
    """Application entry point."""
    lst = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]

    # 1. get third element of the first list
    assert lst[0][2] == 3  # noqa: PLR2004

    # 2. get the first element of the second list
    assert lst[1][0] == 4  # noqa: PLR2004

    # 3. get the second element of the third list
    assert lst[2][1] == 8  # noqa: PLR2004


if __name__ == "__main__":
    main()
