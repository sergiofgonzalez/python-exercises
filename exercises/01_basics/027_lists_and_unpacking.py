"""Illustrates the basics of lists and unpacking."""


def main() -> None:
    """Application entry point."""
    months = ["January", "February", "March", "April", "May", "June"]
    # 1. basic indexing
    print(f"first month: {months[0]}")
    print(f"fourth month: {months[3]}")
    assert months[0] == "January"
    assert months[3] == "April"
    print("-" * 35)

    # 2. basic indexing with negative indices
    print(f"month before last: {months[-2]}")
    print(f"last month: {months[-1]}")
    assert months[-2] == "May"
    assert months[-1] == "June"
    print("-" * 35)

    # 3. unpacking the months in their vars
    jan, feb, mar, apr, may, jun = months
    print(f"{jan = }")
    print(f"{feb = }")
    print(f"{mar = }")
    print(f"{apr = }")
    print(f"{may = }")
    print(f"{jun = }")


if __name__ == "__main__":
    main()
