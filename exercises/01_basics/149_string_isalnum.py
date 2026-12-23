"""Exploring isalnum behavior."""


def main() -> None:
    """Application entry point."""
    s1 = "123@!"
    assert not s1.isalnum()

    s2 = "123asdf"
    assert s2.isalnum()

    s3 = ""
    assert not s3.isalnum()

    s4 = "ben kenobi"
    assert not s4.isalnum()

    s5 = "obi_wan"
    assert not s5.isalnum()
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
