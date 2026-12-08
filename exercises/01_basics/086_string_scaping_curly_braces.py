"""Illustrates how to escape curly braces in f-strings."""


def main() -> None:
    """Application entry point."""
    item = {"name": "Vacuum", "price": 130.675}
    # you escape curly braces in an f-string by simply doubling them :)
    print(f"{item['name']}: {{{item['price']}}}")
    print("=" * 50)


if __name__ == "__main__":
    main()
