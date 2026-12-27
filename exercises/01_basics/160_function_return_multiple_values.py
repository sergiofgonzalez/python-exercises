"""Illustrates how a function can return multiple values."""


def foo() -> tuple[str, str, str]:
    """Return three values."""
    return "foo", "bar", "baz"


def main() -> None:
    """Application entry point."""
    s1, s2, s3 = foo()
    assert s1 == "foo"
    assert s2 == "bar"
    assert s3 == "baz"
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
