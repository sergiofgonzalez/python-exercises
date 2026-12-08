"""Illustrates the special functions `id` and `bit_length`."""


def main() -> None:
    """Application entry point."""
    int_num = 2
    fp_num = 123.456
    s = "Hello"

    # id() returns the memory location of an object
    # bit_length() returns the number of bits needed to write an int in
    # binary, excluding the sign and leading zeros (ints only)
    print(f"{int_num = } : 0x{id(int_num):x} ({int_num.bit_length() = })")
    print(f"{fp_num = } : 0x{id(fp_num):x}")
    print(f"{s  = } : 0x{id(s):x}")
    s1 = "Hello"
    print(f"{s1 = } : 0x{id(s1):x}")


if __name__ == "__main__":
    main()
