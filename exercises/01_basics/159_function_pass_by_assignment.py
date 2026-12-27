"""Demonstrate that in Python arguments are always passed by assignment.

When a function receives an argument, it becomes a new name, so what the
function does to the object depends on whether it mutates or rebinds the
parameter: if it mutates it, the caller's object will get updated, otherwise,
it won't.
"""


def print_value_and_mem_address(label: str, arg: object) -> None:
    """Print the label followed by the arg value and its address."""
    print(f"{label}: {arg = } ({hex(id(arg))})")


def update_arg(arg: object, *, rebind: bool = False) -> None:
    """Updates the value of arg in different ways depending on the type."""
    print_value_and_mem_address(">>> Received", arg)
    match arg:
        case int():
            arg *= 2
        case str():
            arg = arg.lower()  # actually, this is rebinding
        case tuple():
            arg = (arg[1], arg[0])  # actually, this is rebinding
        case list():
            if rebind:
                arg = list(reversed(arg))
            else:
                arg[1] = "catorce"
        case Person():
            if rebind:
                arg = Person("New")
            else:
                arg.name = arg.name + "-updated"
        case _:
            print("Ooops, scenario fell through the cracks")
    print_value_and_mem_address(">>> Returned", arg)


class Person:
    """A person with a name.

    Attributes:
        name: The name of the person.
    """

    def __init__(self, name: str) -> None:
        """Initialize the person instance."""
        self.name = name

    def __repr__(self) -> str:
        """Return a developer-facing representation of the instance."""
        return f"Person(name={self.name!r})"


def main() -> None:
    """Application entry point."""
    # 1. int: works as 'by value', as int is an immutable type
    # - the function receives the same object sent (same mem address)
    # - when updating it, Python's make the local name point to a new object
    # while the caller's name still points to the old one.
    # => the caller's value won't be changed
    n = 5
    print_value_and_mem_address("Before", n)
    update_arg(n)
    print_value_and_mem_address("After", n)
    print("-" * 35)

    # 2. string: works as 'by value', as str is an immutable type
    # - the function receives the same object sent (same mem address)
    # - when updating it, Python's make the local name point to a new object
    # while the caller's name still points to the old one.
    # => the caller's value won't be changed
    s = "HELLO"
    print_value_and_mem_address("Before", s)
    update_arg(s)
    print_value_and_mem_address("After", s)
    print("-" * 35)

    # 3. tuple, works as 'by value', as tuple is an immutable type, so only a
    # rebinding is possible (no way to change its internal state)
    # - the function receives the same object sent (same mem address)
    # - when updating it, Python's make the local name point to a new object
    # while the caller's name still points to the old one.
    # => the caller's value won't be changed
    t = (1, "one")
    print_value_and_mem_address("Before", t)
    update_arg(t, rebind=True)
    print_value_and_mem_address("After", t)
    print("-" * 35)

    # 4.a) list, works as 'by reference', because it's mutable, if no rebinding
    # - the function receives the same object sent (same mem address)
    # - when updating it, Python use the same caller's variable.
    # => the caller's value will be changed, but not its mem address.
    lst = ["one", "two"]
    print_value_and_mem_address("Before", lst)
    update_arg(lst)
    print_value_and_mem_address("After", lst)
    print("-" * 35)

    # 4.b) list, works as 'by value', if you rebind the received arg
    # - the function receives the same object sent (same mem address)
    # - when rebinding it, Python's make the local name point to a new object
    # while the caller's name still points to the old one.
    # => the caller's value won't be changed
    lst = ["one", "two"]
    print_value_and_mem_address("Before", lst)
    update_arg(lst, rebind=True)
    print_value_and_mem_address("After", lst)
    print("-" * 35)

    # 5.a) custom class, works as by reference, because it's mutable, when no
    # rebinding
    # - the function receives the same object sent (same mem address)
    # - when updating it, Python use the same caller's variable.
    # => the caller's value will be changed, but not its mem address.
    p = Person("Inma")
    print_value_and_mem_address("Before", p)
    update_arg(p)
    print_value_and_mem_address("After", p)
    print("-" * 50)

    # 5.a) custom class, works as 'by value', if you rebind the received arg
    # - the function receives the same object sent (same mem address)
    # - when rebinding it, Python's make the local name point to a new object
    # while the caller's name still points to the old one.
    # => the caller's value won't be changed
    p = Person("Inma")
    print_value_and_mem_address("Before", p)
    update_arg(p, rebind=True)
    print_value_and_mem_address("After", p)
    print("-" * 50)


if __name__ == "__main__":
    main()
