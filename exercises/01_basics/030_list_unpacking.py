"""More exercises of list unpacking."""


def main() -> None:
    """Application entry point."""
    lst = [("jane", 21), ("john", 32), ("jill", 45), ("jack", 23)]
    # 1. Getting last tuple using indexing
    jack_item = lst[-1]
    assert jack_item == ("jack", 23)

    # 2. unpacking its components
    name, age = lst[-1]
    assert name == "jack"
    assert age == 23  # noqa: PLR2004

    print(f"Hello to {name!r} who turns {age} today")

    # 3. Getting the last elements using unpacking
    *_, jack_item = lst
    assert jack_item == ("jack", 23)
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
