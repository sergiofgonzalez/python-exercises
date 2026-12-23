"""Illustrates how to parse a string into a timezone-aware datetime object."""

from datetime import datetime


def main() -> None:
    """Application entry point."""
    # 1. Parsing string in ISO format using format codes
    s1 = "1974-02-05T14:05:18"
    dt1 = datetime.strptime(s1, "%Y-%m-%dT%H:%M:%S").astimezone()
    print(f"{dt1 = }")

    # alternatively, we could have used .fromisoformat()
    dt1 = datetime.fromisoformat(s1).astimezone()
    print(f"{dt1 = }")

    # 2. Parsing a non-std datetime string
    s2 = "17/05/2008 23:15:47"
    dt2 = datetime.strptime(s2, "%d/%m/%Y %H:%M:%S").astimezone()
    print(f"{dt2 = }")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
