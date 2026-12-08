"""Illustrates how to generate a str from the elements of a list."""


def main() -> None:
    """Application entry point."""
    lst = ["a", "b", "c", "alpha", "beta", "gamma", 1, 2, 3, 4, 5]

    # 1. initial implementation
    result_str = "".join(str(item) for item in lst)
    print(f"{result_str = }")

    # 2. small optimization, that is actually slower
    result_str = "".join(
        str(item) if not isinstance(item, str) else item for item in lst
    )
    print(f"{result_str = }")

    # 3. using higher-order functions
    result_str = "".join(map(str, lst))
    print(f"{result_str = }")


if __name__ == "__main__":
    main()
