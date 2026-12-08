"""Illustrates how to copy the elements of a list using the slicing syntax."""


def main() -> None:
    """Application entry point."""
    lst_1 = ["uno", "dos", "tres", "catorce"]
    lst_2 = lst_1[:]
    assert lst_1 == lst_2
    print("-" * 35)

    # checking it's an actual copy and not an alias
    lst_1[-1] = "cuatro"
    assert lst_1 != lst_2
    assert lst_2[-1] == "catorce"
    print("=" * 50)


if __name__ == "__main__":
    main()
