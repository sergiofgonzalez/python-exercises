"""Illustrate the variable scope rules for global variables in Python.

global variable: the one declared outside of any function.
- Visible to any code after the declaration.
- Can't be modified in any of the functions, unless the function uses `global`.
- A variable in a function with the same name as the global variable will hide
the global variable (shadow).
"""

name = "Inma"

print(f"reading global variable outside of any function: {name}")

name = "Adri"
print("-" * 35)


def update_global(new_name: str) -> None:
    """Prints the before value of NAME and then assigns the new name to it."""
    global name  # noqa: PLW0603
    name = new_name


def main() -> None:
    """Application entry point."""
    assert name == "Adri"
    print(f"{name = }")

    # uncomment to see the errors (even above as NAME might not have been i
    # nitialized)
    # NAME = "Mari"  # noqa: ERA001
    print("-" * 35)

    update_global("Mari")
    assert name == "Mari"
    print(f"{name = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
