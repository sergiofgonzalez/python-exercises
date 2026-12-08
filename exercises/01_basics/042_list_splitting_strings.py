"""Illustrates how to split a string to create a list of strings."""

data_str = """
1001,Homework,5
1002,Laundry,3
1003,Grocery,4
"""


def main() -> None:
    """Application entry point."""
    lines = data_str.split()
    fields = [line.split(",") for line in lines]
    assert fields == [
        ["1001", "Homework", "5"],
        ["1002", "Laundry", "3"],
        ["1003", "Grocery", "4"],
    ]
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
