"""Illustrates getters and setters with property() and decorators."""


class PersonV1:
    """A person with a validated name and age, using `property()`.

    Attributes:
        name: The person's name; never empty.
        age: The person's age, never negative.
    """

    # Declares the instance attributes for readers and type checkers; no class
    # attribute is created.
    _name: str
    _age: int

    def __init__(self, name: str, age: int) -> None:
        """Initialize a PersonV1 instance."""
        self.name = name
        self.age = age

    def _get_name(self) -> str:
        """Return the person's name."""
        return self._name

    def _set_name(self, name: str) -> None:
        """Set the person's name.

        Raises:
            ValueError: If `name` is empty.
        """
        if not name:
            msg = "name must be a non-empty string."
            raise ValueError(msg)
        self._name = name

    def _del_name(self) -> None:
        """Prevent deleting the name."""
        msg = "Can't delete name"
        raise AttributeError(msg)

    def _get_age(self) -> int:
        """Return the person's age."""
        return self._age

    def _set_age(self, age: int) -> None:
        """Set the person's age.

        Raises:
            ValueError: If `age` is negative.
        """
        if age < 0:
            msg = "age must be a non-negative integer."
            raise ValueError(msg)
        self._age = age

    def _del_age(self) -> None:
        """Prevent deleting the age."""
        msg = "Can't delete age"
        raise AttributeError(msg)

    # Wiring the getters/setters/deleters
    name = property(
        _get_name,
        _set_name,
        _del_name,
        doc="The person's name, never empty.",
    )
    age = property(
        _get_age,
        _set_age,
        _del_age,
        doc="The person's age, never negative.",
    )

    def __repr__(self) -> str:
        """Return the developer-facing representation of the instance."""
        return f"{type(self).__name__}({', '.join(f'{k}={v!r}' for k, v in self.__dict__.items())})"  # noqa: E501


class PersonV2:
    """A person with a validated name and age, using decorators.

    Attributes:
        name: The person's name; never empty.
        age: The person's age, never negative.
    """

    # Declares the instance attributes for readers and type checkers; no class
    # attribute is created.
    _name: str
    _age: int

    def __init__(self, name: str, age: int) -> None:
        """Initialize a PersonV2 instance."""
        # Assign through the properties so the setters' validation runs.
        self.name = name
        self.age = age

    @property
    def name(self) -> str:
        """The person's name, never empty."""
        return self._name

    @name.setter
    def name(self, name: str) -> None:
        """Set the person's name.

        Raises:
            ValueError: If `name` is empty.
        """
        if not name:
            msg = "name must be a non-empty string."
            raise ValueError(msg)
        self._name = name

    @name.deleter
    def name(self) -> None:
        """Prevent deleting the name."""
        msg = "Can't delete name"
        raise AttributeError(msg)

    @property
    def age(self) -> int:
        """The person's age, never negative."""
        return self._age

    @age.setter
    def age(self, age: int) -> None:
        """Set the person's age.

        Raises:
            ValueError: If `age` is negative.
        """
        if age < 0:
            msg = "age must be a non-negative integer."
            raise ValueError(msg)
        self._age = age

    @age.deleter
    def age(self) -> None:
        """Prevent deleting the age."""
        msg = "Can't delete age"
        raise AttributeError(msg)

    def __repr__(self) -> str:
        """Return the developer-facing representation of the instance."""
        return f"{type(self).__name__}({', '.join(f'{k}={v!r}' for k, v in self.__dict__.items())})"  # noqa: E501


def main() -> None:
    """Application entry point."""
    # 1. instantiate an instance and print the internal fields
    p1 = PersonV1("Alice", 57)
    print(f"{p1 = }")
    print("-" * 35)

    # 2. set and get the name and age
    p1.name = "Bob"
    p1.age = 52
    print(f"{p1 = }")
    print("-" * 35)

    try:
        p1.name = ""
    except Exception as e:  # noqa: BLE001
        print(f"Got expected {type(e).__name__}: {e}")
    else:
        msg = "Setting empty name shouldn't be allowed"
        raise AssertionError(msg)

    try:
        p1.age = -1
    except Exception as e:  # noqa: BLE001
        print(f"Got expected {type(e).__name__}: {e}")
    else:
        msg = "Setting negative age shouldn't be allowed"
        raise AssertionError(msg)
    print("-" * 35)

    ## PersonV2 assertions
    # 3. instantiate an instance and print the internal fields
    p2 = PersonV2("Alice", 57)
    print(f"{p2 = }")
    print("-" * 35)

    # 4. set and get the name and age
    p2.name = "Bob"
    p2.age = 52
    print(f"{p2 = }")
    print("-" * 35)

    try:
        p2.name = ""
    except Exception as e:  # noqa: BLE001
        print(f"Got expected {type(e).__name__}: {e}")
    else:
        msg = "Setting empty name shouldn't be allowed"
        raise AssertionError(msg)

    try:
        p2.age = -1
    except Exception as e:  # noqa: BLE001
        print(f"Got expected {type(e).__name__}: {e}")
    else:
        msg = "Setting negative age shouldn't be allowed"
        raise AssertionError(msg)


if __name__ == "__main__":
    main()
