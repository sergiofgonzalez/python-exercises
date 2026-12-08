"""Illustrates how to use string conversions in f-strings."""


def say_hello() -> str:
    """Returns a canned greeting."""
    return "Hello, world!"


def main() -> None:
    """Application entry point."""
    # 1. self-documenting prints with nums
    x = 57
    print(f"{x=}")
    print(f"{x = }")

    # 2. self-documenting prints with strings
    x = "hello"
    print(f"{x=}")
    print(f"{x = }")

    # 3. conversion with repr() in nums
    x = 57
    print(f"{x!r}")

    # 3. conversion with repr() in strings
    x = "hello"
    print(f"{x!r}")

    # 4. using = with function calls (any expr would work too!)
    print(f"{say_hello() = }")


if __name__ == "__main__":
    main()
