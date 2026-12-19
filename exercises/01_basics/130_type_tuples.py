"""Illustrates how to annotate tuples."""


def main() -> None:
    """Application entry point."""
    t1: tuple[int, int, float, str] = (1, 2, 3.21, "foo")
    t2: tuple[int, ...] = (1, 2, 3, 4, 5)
    t3: tuple[int, ...] = (1, 2, 3, 4, 5, 6, 7, 8)

    print(f"{t1 = }")
    print(f"{t2 = }")
    print(f"{t3 = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
