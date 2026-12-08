"""Illustrates how to use map to transform a given list."""


def main() -> None:
    """Application entry point."""
    strs = ["1.23", "4.56", "7.89"]
    floats = map(float, strs)
    assert list(floats) == [1.23, 4.56, 7.89]
    for item in floats:
        assert isinstance(item, float)
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
