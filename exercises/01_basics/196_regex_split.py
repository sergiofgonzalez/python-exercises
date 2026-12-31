"""Illustrate how to split messy data with a regular expression."""

import re

MESSY_LINE_WITH_FIELDS = "field1,field2;field3;field4_field5"


def main() -> None:
    """Application entry point."""
    field_sep = r",|;|_"  # alt: r"[,;_]"" (character class) is simpler
    pattern = re.compile(field_sep)
    fields = pattern.split(MESSY_LINE_WITH_FIELDS)
    print(f"{fields = }")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
