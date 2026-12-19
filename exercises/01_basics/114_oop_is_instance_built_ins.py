"""Illustrates the use of isinstance with built-in types."""


def main() -> None:
    """Application entry point."""
    # 1. strings
    s = "Hello"
    assert isinstance(s, str)

    # 2. tuple
    t = ("Hello", 15)
    assert isinstance(t, tuple)

    # 3. dicts
    d = {"Spain": "Madrid"}
    assert isinstance(d, dict)

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
