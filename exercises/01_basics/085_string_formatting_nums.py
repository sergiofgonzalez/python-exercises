"""Illustrates how to format numbers with format specifiers."""


def main() -> None:
    """Application entry point."""
    fmt = ">38"
    # 1. using thousand separators
    num = 1000000007
    print(f"{'thousand separators: ':{fmt}}{num = :,}")

    # 2. using two decimal digits
    num = 1.23456
    print(f"{'two decimal digits: ':{fmt}}{num = :.2f}")

    # 3. using four decimal digits
    num = 1.23456
    print(f"{'four decimal digits: ':{fmt}}{num = :.4f}")

    # 4. using scientific notation (you can use both e and E)
    num = 0.00000000412733
    print(f"{'scientific notation E: ':{fmt}}{num = :E}")
    print(f"{'scientific notation e: ':{fmt}}{num = :e}")

    # 5. using general notation
    num = 0.00000000412733
    print(f"{'using general notation g: ':{fmt}}{num = :g}")
    print(f"{'using general notation G: ':{fmt}}{num = :G}")

    # 5. using general notation with a given number of digits
    num = 0.00000000412733
    print(f"{'using G and two digits: ':{fmt}}{num = :.2G}")
    print(f"{'using G and four digits: ':{fmt}}{num = :.4G}")

    # 6. using percentages
    num = 0.179323
    print(f"{'using percentage format: ':{fmt}}{num = :%}")

    # 6. using percentages with a given number of decimal digits
    num = 0.179323
    print(f"{'using percentage two decimal digits: ':{fmt}}{num = :.2%}")

    # 7. hex
    num = 12
    print(f"{'using hex with chars in lowercase: ':{fmt}}{num = :x}")
    print(f"{'using hex with chars in lowercase: ':{fmt}}{num = :X}")

    # 8. hex value prefixed by 0x
    num = 12
    print(f"{'using hex prefixed by 0x: ':{fmt}}{num = :#x}")

    # 8. bin value
    num = 12
    print(f"{'using bin format: ':{fmt}}{num = :b}")

    print("=" * 50)


if __name__ == "__main__":
    main()
