"""Illustrate how to extract delimited data from a single line."""

import re

DATA = "fld1_,fld2__,fld3,,__fld4_,_fld5"
EXPECTED = ["fld1", "fld2", "fld3", "fld4", "fld5"]


def main() -> None:
    """Application entry point."""
    # 1. The most direct way is using re.split()
    sep_pattern = r"_*,+_*"
    actual = re.split(sep_pattern, DATA)
    assert actual == EXPECTED
    print(f"Successfully split data using '{sep_pattern}': {actual = }")
    print("-" * 35)

    # 2. Using re.findall() is also possible
    fld_pattern = r"[a-z]+[0-9]+"
    actual = re.findall(fld_pattern, DATA)
    assert actual == EXPECTED
    print(f"Successfully found data using '{fld_pattern}': {actual = }")

    print("=" * 50)


if __name__ == "__main__":
    main()
