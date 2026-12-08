"""Illustrates how to use dict.get() supplying default values."""


def main() -> None:
    """Application entry point."""
    person = {"name": "inma", "age": 56}
    print(f"{person['name']} ({person['age']})")
    print(f"{person.get('name')} ({person.get('age')})")

    # get allows you to specify a default value when the dict doesn't hold the
    # key
    print(
        f"{person.get('name')} ({person.get('age')}) "
        f"/ nationality: {person.get('nationality', 'N/A')}"
    )


if __name__ == "__main__":
    main()
