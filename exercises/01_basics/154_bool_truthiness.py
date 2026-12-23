"""Illustrate the boolean coalescing rules."""


def print_coalescing_result(arg: object) -> None:
    """Checks the arg against True/False printing the result."""
    start_str = f"{arg = } of type {type(arg).__name__} coalesced to"
    if arg:
        print(f"{start_str} True")
    else:
        print(f"{start_str} False")


def main() -> None:
    """Application entry point."""
    # 1. numbers coalesce to True except for 0, which coalesces to False
    print_coalescing_result(-1)
    print_coalescing_result(1)
    print_coalescing_result(0)
    print("-" * 35)

    # 2. empty strings coalesce to False, rest of strings to True
    print_coalescing_result("Hi!")
    print_coalescing_result("")
    print("-" * 35)

    # 3. collections coalesce to False when empty, otherwise to True
    print_coalescing_result(["Hi!"])
    print_coalescing_result([""])
    print_coalescing_result([])

    print_coalescing_result({"": ""})
    print_coalescing_result({"hello": "hola"})
    print_coalescing_result({})

    print_coalescing_result({""})
    print_coalescing_result({"hello"})
    print_coalescing_result(set())

    print_coalescing_result(("",))
    print_coalescing_result(("hello", "hola"))
    print_coalescing_result(())
    print("-" * 35)

    # 4. Coalescing is not the same as *being* the type
    done = False
    assert isinstance(done, bool)

    name = "Inma"
    name = name or "stranger"
    assert isinstance(name, str)
    assert isinstance(name or "stranger", str)
    print("=" * 50)


if __name__ == "__main__":
    main()
