"""Illustrate the use of nonlocal for modifying vars in nested functions.

A variable defined in an outer scope can be read by any nested function, but
`nonlocal` is needed to modify it in a nested function.
If you redeclare the same name without using nonlocal, a new variable will be
created shadowing the one defined in the outer scope.
"""


def say_hello() -> None:
    """Read and rebind an outer variable.

    `read_name()` only reads `name`, so it needs no nonlocal.
    `update_name()` assigns to it, so it must declare `name` as nonlocal.
    """
    name = "Charlize"

    def read_name() -> str:
        """Print a marker and the value of name."""
        print(f"read_name: {name = }")
        return name

    def update_name() -> str:
        """Update name using nonlocal printing the before and after value."""
        nonlocal name
        print(f"update_name: before -> {name = }")
        name += " Theron"
        print(f"update_name: after -> {name = }")
        return name

    print("say_hello: Before update:")
    print(read_name())
    message = update_name()  # message and name refer to the same object
    print(
        f"say_hello: After update: {message = } ({hex(id(message))});"
        f" {name = } ({hex(id(name))})"
    )


def main() -> None:
    """Application entry point."""
    say_hello()


if __name__ == "__main__":
    main()
