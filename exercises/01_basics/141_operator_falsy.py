"""Illustrates falsy values and short-circuiting."""


def return_true() -> bool:
    """Announces itself and returns True."""
    print(">>> return_true")
    return True


def return_false() -> bool:
    """Announces itself and returns False."""
    print(">>> return_false")
    return False


def return_five() -> int:
    """Announces itself and returns 5."""
    print(">>> return_five")
    return 5


def return_zero() -> int:
    """Announces itself and returns 0."""
    print(">>> return_zero")
    return 0


def return_non_empty_str() -> str:
    """Announces itself and returns a non-empty str."""
    print(">>> return_non_empty_str")
    return "foo"


def return_empty_str() -> str:
    """Announces itself and returns an empty str."""
    print(">>> return_empty_str")
    return ""


def main() -> None:
    """Application entry point."""
    # 1. Prompt the user for the name and use `or` to assign a default value
    name = input("Type your name: ").strip()
    name = name or "stranger"
    print(f"Hello, {name}!")
    print("-" * 35)

    # 2. Uses of `and` for short-circuiting
    # non-zero numbers truthy; zero is falsy
    # non-empty strings are truthy; empty strings are falsy

    # a. Using True and False
    # returns False but waits until the second invocation to evaluate
    print(f"{return_true() and return_false() = }")
    print("-" * 35)

    # returns False but short-circuits the evaluation (no 2nd call)
    print(f"{return_false() and return_true() = }")
    print("-" * 35)

    # b. Using 5 and 0
    # returns 0 and waits until the second invocation to evaluate cause 5 is
    # truthy
    print(f"{return_five() and return_zero() = }")
    print("-" * 35)

    # returns 0 but short-circuits the evaluation without doing the 2nd call
    # because zero is already falsy
    print(f"{return_zero() and return_five() = }")
    print("-" * 35)

    # c. Using "foo" and ""
    # returns "" but waits until the second invocation because "foo" is truthy
    print(f"{return_non_empty_str() and return_empty_str() = }")
    print("-" * 35)

    # returns "" but short-circuits the evaluation without doing the 2nd call
    # because "" is falsy
    print(f"{return_empty_str() and return_non_empty_str() = }")

    print("=" * 50)


if __name__ == "__main__":
    main()
