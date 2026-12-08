"""Illustrates how to append items to a list programmatically."""


def main() -> None:
    """Application entry point."""
    lst = []
    for num in range(100):
        lst.append(num)  # noqa: PERF402
    print(lst)


if __name__ == "__main__":
    main()
