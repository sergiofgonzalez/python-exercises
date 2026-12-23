"""Illustrate the built-in functions any and all."""


def main() -> None:
    """Application entry point."""
    # 1. any: True if any of the elements of the iterable are True/truthy
    assert any([0, [], (), set(), {"": ""}])
    assert any([False, False, True])
    assert not any([False])
    assert not any([])

    # 2. all: True if all the elements of the iteraable are True/truthy
    assert not all([0, [], (), set(), {"": ""}])
    assert not all([True, False, True])
    assert all([True])
    assert all([1, 2, 3])

    # this is weird, as the list holds nothing:
    # logic calls this a "vacuous truth: every item in an empty list is truthy"
    assert all([])

    # 4. any/all are typically used in generators
    numbers = [-1, 3, 4, 2, -5]
    assert any(n > 2 for n in numbers)  # noqa: PLR2004
    assert not all(n > 2 for n in numbers)  # noqa: PLR2004

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
