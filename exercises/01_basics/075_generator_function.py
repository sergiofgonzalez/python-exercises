"""Generator expressions within function invocation."""


def main() -> None:
    """Application entry point."""
    # generator expression within function doesn't require parentheses as in
    # (elem for n in iterable)  # noqa: ERA001
    total = sum(n for n in range(1_000_000))
    print(f"{total = :,}")
    print("=" * 50)


if __name__ == "__main__":
    main()
