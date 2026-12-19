"""Illustrates how to create read-only and write-only attributes."""


class Person:
    """A person with a read-only name and a write-only note.

    Attributes:
        name: The person's name; read-only, can only be set in the initializer.
        note: Write-only; assigning adds a note, never empty.
        notes: All the person's notes added so far; read-only, oldest first.
    """

    # Declares the instance attributes for readers and type checkers.
    _name: str
    _notes: list[str]

    def __init__(self, name: str) -> None:
        """Initialize an instance of the Person class."""
        if not name:
            msg = "name must not be empty"
            raise ValueError(msg)
        self._name = name
        self._notes = []

    @property
    def name(self) -> str:
        """The person's name, never empty."""
        return self._name

    @property
    def notes(self) -> tuple[str, ...]:
        """All the person's notes added so far, read-only, oldest first."""
        # Return an immutable copy so callers can't modify the internal list
        return tuple(self._notes)

    def _add_note(self, note: str) -> None:
        """Add a note to the person's notes."""
        if not note:
            msg = "note must not be empty"
            raise ValueError(msg)
        self._notes.append(note)

    note = property(
        fset=_add_note, doc="Write-only: assigning adds a note; never empty."
    )

    def __repr__(self) -> str:
        """Return the developer-facing representation of a Person."""
        class_name = type(self).__name__
        fields = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{class_name}({fields})"


def main() -> None:
    """Application entry point."""
    # 1. basic instantiation and repr()
    p = Person("Alice")
    print(f"{p = }")
    print("-" * 35)

    # 2. name is read-only
    try:
        # pyrefly: ignore[read-only]
        p.name = "Bob"
    except Exception as e:  # noqa: BLE001
        print(f"Expected error caught: {type(e).__name__}: {e}")
    else:
        msg = "name must be read-only"
        raise AssertionError(msg)
    print(f"{p.name = }")
    print("-" * 35)

    # 3. note is write-only, notes is read-only
    try:
        _ = p.note
    except Exception as e:  # noqa: BLE001
        print(f"Expected error caught: {type(e).__name__}: {e}")
    else:
        msg = "note must be write-only"
        raise AssertionError(msg)
    p.note = "Prefers e-mail."
    print(f"{p = }")
    print(f"{p.notes = }")

    p.note = "Favorite color is pink"
    print(f"{p = }")
    print(f"{p.notes = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
