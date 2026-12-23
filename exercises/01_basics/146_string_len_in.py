"""Illustrates the use of len and in in strings."""


def main() -> None:
    """Application entry point."""
    # 1. Regular string
    print(f"{len("foo") = }")

    # 2. String with emojis
    print(f"{len("😱") = }")
    print(f"{len("🛩️") = }")
    # 🛩️ is two codepoints:
    print([hex(ord(c)) for c in "🛩️"])

    # 3. Using in
    assert "son" in "Jason Isaacs"  # noqa: PLR0133
    assert "i" not in "team"  # noqa: PLR0133
    assert "🛩️" in "wheels down 🛩️ in Chicago"  # noqa: PLR0133

    print("=" * 50)


if __name__ == "__main__":
    main()
