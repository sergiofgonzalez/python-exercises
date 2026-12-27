"""Using break and continue in loops."""


def main() -> None:
    """Application entry point."""
    nums = [1, 2, 3, 4, 5]
    for n in nums:
        if n % 3 == 0:
            continue
        if n == 4:  # noqa: PLR2004
            break
        print(f"processing {n = }")

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
