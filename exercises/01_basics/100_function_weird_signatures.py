"""Illustrates the use of / and * in function signatures."""


def weird(
    param1: str, param2: str, *, prefix: str | None = None, **kwargs: str
) -> None:
    """Dummy function with a weird signature that prints the args received."""
    print(f"{' weird() ':*^35}")
    print(f"{param1 = }")
    print(f"{param2 = }")
    print(f"{prefix = }")
    print(f"{kwargs = }")
    print("*" * 35)


def normal(
    param1: str, param2: str, prefix: str | None = None, **kwargs: str
) -> None:
    """Dummy function with a weird signature that prints the args received."""
    print(f"{' weird() ':*^35}")
    print(f"{param1 = }")
    print(f"{param2 = }")
    print(f"{prefix = }")
    print(f"{kwargs = }")
    print("*" * 35)


def main() -> None:
    """Application entry point."""
    # 1. passing only the positional params
    weird("p1", "p2")
    print("-" * 35)

    # 2. passing only the positional params by name, with order inverted
    weird(param2="p2", param1="p1")
    print("-" * 35)

    # 3. passing the positional params and prefix as positional
    # this will fail, '*' indicates that the following params are named, not
    # positional
    try:
        # pyrefly: ignore[bad-argument-count]
        weird("p1", "p2", "other")
    except Exception as e:  # noqa: BLE001
        print(f"Expected exception: {e} ({type(e).__name__})")
    print("-" * 35)

    # 4. passing a named parameter, other than prefix
    weird("p1", "p2", some="some")
    print("-" * 35)

    # 5. same when passing multiple named params, other than prefix
    weird("p1", "p2", some="some", other="other", values="values")
    print("-" * 35)

    # 6. passing multiple named params, including prefix
    # note that it doesn't need to be in the signature order
    weird(
        "p1", "p2", some="some", other="other", values="values", prefix="yay"
    )
    print("-" * 35)

    # 7. invoking normal, the only difference is that prefix can be positional
    # and therfore the following call works
    normal("p1", "p2", "other")
    print("=" * 50)


if __name__ == "__main__":
    main()
