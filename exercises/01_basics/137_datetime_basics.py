"""Illustrates the basics of datetime objects."""

from datetime import UTC, date, datetime, time


def main() -> None:
    """Application entry point."""
    # 1. variable that holds today's date (naive)
    today = date.today()  # noqa: DTZ011
    print(f"{today = }")

    # 2. variable that holds today's date (timezone aware)
    today = datetime.now().astimezone().date()
    print(f"{today = }")

    # 3. variable that holds 1st day of 2027
    # days go from 1..31, months go from 1..12
    first_day_2027 = date(2027, 1, 1)
    print(f"{first_day_2027 = }")

    # 4. variable that holds noon's time
    noon = time(12, 0, 0)
    print(f"{noon = }")

    # 5. current datetime
    curr_dt = datetime.now().astimezone()
    print(f"{curr_dt = }")

    # 6. custom datetime
    custom_dt = datetime(1974, 2, 5, 14, 5, 48, tzinfo=UTC)
    print(f"{custom_dt = }")

    # 7. subtracting noon time from today's date
    try:
        # pyrefly: ignore[unsupported-operation]
        today - noon
    except Exception as e:  # noqa: BLE001
        print(f"Exception: {type(e).__name__}: {e}")

    # 8. Convert a date to datetime
    today_dt = datetime(today.year, today.month, today.day).astimezone()
    print(f"{today_dt = }")

    # 9. Combining a date and a time
    today_noon_dt = datetime.combine(today, noon)
    print(f"{today_noon_dt = }")

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
