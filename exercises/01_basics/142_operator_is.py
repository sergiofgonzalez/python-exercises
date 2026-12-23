"""Illustrates the use of the `is` operator."""


class PersonDefaultEq:
    """A person with a name and an age.

    Attributes:
        name: The name of the person.
        age: The age of the person, not validated.
    """

    def __init__(self, name: str, age: int) -> None:
        """Initialize a Person instance."""
        self.name = name
        self.age = age


class PersonCustomEq(PersonDefaultEq):
    """A person with an __eq__ method that makes two instances equal if their attributes match."""  # noqa: E501

    # Declaring the class as non-hashable
    __hash__ = None

    def __eq__(self, other: object) -> bool:
        """Return True if the attribute values of the instances are the same; False otherwise."""  # noqa: E501
        if not isinstance(other, PersonCustomEq):
            return NotImplemented
        return self.name == other.name and self.age == other.age


def main() -> None:
    """Application entry point."""
    # 1. strings with the same content are identical
    s1 = "hello"
    s2 = "hello"
    assert s1 == s2
    assert s1 is s2
    print("-" * 35)

    # 2. same numbers are also identical
    n1 = 5
    n2 = 5
    assert n1 == n2
    assert n1 is n2
    print("-" * 35)

    # 3. same boolean values are also identical
    b1 = True
    b2 = True
    b3 = False
    b4 = False
    assert b1 == b2
    # pyrefly: ignore[unnecessary-comparison]
    assert b1 is b2
    assert b3 == b4
    # pyrefly: ignore[unnecessary-comparison]
    assert b3 is b4
    print("-" * 35)

    # 4. Comparing class instances identity when there's no __eq__ implemented
    p1 = PersonDefaultEq("Adrian", 18)
    p2 = PersonDefaultEq("Adrian", 18)
    p1_alias = p1
    assert p1 != p2
    assert p1 is not p2
    assert p1 is p1_alias
    print("-" * 35)

    # Now with a class that implements __eq__ based on the class attributes
    p1_eq = PersonCustomEq("Adrian", 18)
    p2_eq = PersonCustomEq("Adrian", 18)
    p1_eq_alias = p1_eq
    assert p1_eq == p2_eq
    assert p1_eq is not p2_eq
    assert p1_eq is p1_eq_alias
    print("-" * 35)

    # 5. Comparing lists
    lst1 = [1, 2, 3]
    lst2 = [1, 2, 3]
    lst1_alias = lst1
    assert lst1 == lst2
    assert lst1 is not lst2
    assert lst1 is lst1_alias
    print("=" * 50)


if __name__ == "__main__":
    main()
