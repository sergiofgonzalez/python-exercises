"""Illustrates how to find the first match in a list of iterable."""


def main() -> None:
    """Application entry point."""
    names = ["Linda", "Tiffany", "Florina", "Jovann"]

    # 1. Find the first name whose length is 7
    name_lengths = [len(name) for name in names]
    pos = name_lengths.index(7)
    print(f"{names[pos] =}")
    assert len(names[pos]) == 7  # noqa: PLR2004
    for i in range(pos):
        assert len(names[i]) != 7  # noqa: PLR2004

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
