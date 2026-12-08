"""Illustrates how to convert a dict into a list."""


def main() -> None:
    """Application entry point."""
    person = {"name": "Alice", "age": 25}

    # applying list() to a dict only gets you the keys
    lst = list(person)
    print(f"{lst = }")
    assert lst == ["name", "age"]
    print("-" * 35)

    # dict.items() return an iterable on the key-values
    items = person.items()
    print(f"{list(items) = }")
    assert list(items) == [("name", "Alice"), ("age", 25)]
    print("-" * 35)

    # dict.keys() return an iterable over the keys
    keys = person.keys()
    print(f"{keys = }")
    assert list(keys) == ["name", "age"]
    print("-" * 35)

    # dict.values() return an iterable over the values
    values = person.values()
    print(f"{values = }")
    assert list(values) == ["Alice", 25]
    print("-" * 35)

    # iteration
    for k in person:  # noqa: PLC0206
        print(f"key={k!r}, value={person[k]}")
    print("-" * 35)

    # it's more idiomatic to use dict.items() and unpacking
    for key, value in person.items():
        print(f"key={key!r}, value={value}")
    print("-" * 35)


if __name__ == "__main__":
    main()
