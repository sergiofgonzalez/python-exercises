"""Additional examples on list comprehensions."""


def main() -> None:
    """Application entry point."""
    months = [
        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "June",
        "July",
        "Aug",
        "Sep",
        "Oct",
        "Nov",
        "Dec",
    ]
    years = range(2020, 2025 + 1)
    calendar_vectors = [
        [f"{month}, {year}" for year in years] for month in months
    ]
    print(f"{calendar_vectors = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
