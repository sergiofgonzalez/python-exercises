"""Illustrates sorting lists of random instances with a custom function."""


class Person:
    """Represents a person."""

    def __init__(self, name: str, age: int) -> None:
        """Person instance initializer."""
        self.name = name
        self.age = age

    def __repr__(self) -> str:
        """Developer-level representation of a Person instance."""
        return f"Person(name={self.name}, age={self.age})"


def main() -> None:
    """Application entry point."""
    p1 = Person("Alice", 23)
    print(f"{p1 = }")
    p2 = Person("Bob", age=18)
    print(f"{p2 = }")
    p3 = Person("Charlie", 20)
    print(f"{p3 = }")

    lst = [p1, p2, p3]
    sorted_lst_by_age = sorted(lst, key=lambda p: p.age)
    print(f"{sorted_lst_by_age =}")


if __name__ == "__main__":
    main()
