"""Creating combination of elements using list comprehensions and tuples."""


def main() -> None:
    """Application entry point."""
    xs = range(-1, 5 + 1)
    ys = range(1 + 1)
    combinations = [(x, y) for y in ys for x in xs]
    print(f"{combinations = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
