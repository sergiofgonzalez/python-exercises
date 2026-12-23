"""Illustrates how to compute time differences."""

from datetime import date, datetime, timedelta


def get_date_n_days_after_today(num_days: int) -> date:
    """Return num_days days after today, in the local timezone."""
    today = datetime.now().astimezone().date()
    n_days = timedelta(days=num_days)
    return today + n_days


def get_date_n_days_before_today(num_days: int) -> date:
    """Return num_days days before today, in the local timezone."""
    today = datetime.now().astimezone().date()
    n_days = timedelta(days=num_days)
    return today - n_days


def main() -> None:
    """Application entry point."""
    # 1. difference between now and 1974-02-05
    curr_dt = datetime.now().astimezone()
    birth_date = datetime(1974, 2, 5).astimezone()
    diff_delta = curr_dt - birth_date
    print(f"{diff_delta = } ({type(diff_delta).__name__})")
    print("-" * 35)

    # 2. number of days between those dates
    print(f"{diff_delta.days = }")
    print("-" * 35)

    # 3. number of seconds between those dates
    print(f"{diff_delta.seconds = }")
    total_sec = diff_delta.days * 24 * 60 * 60 + diff_delta.seconds
    print(f"manual: {total_sec = :,}")
    print(f"native: {diff_delta.total_seconds() = :,.0f}")
    print("-" * 35)

    # 4. Test the get_date_n_days_after_today
    print(f"{get_date_n_days_after_today(10) = }")
    print("-" * 35)

    # 5. Test the get_date_n_days_before_today
    print(f"{get_date_n_days_before_today(10) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
