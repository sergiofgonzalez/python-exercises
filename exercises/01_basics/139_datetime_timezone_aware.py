"""Illustrates how to build timezone-aware datetime objects."""

from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo


def main() -> None:
    """Application entry point."""
    # 1. Creating a timezone-aware datetime by creating a Timezone object
    # CET = UTC +1 hour
    my_tz = timezone(timedelta(hours=1))
    tz_aware_dt = datetime(2026, 12, 20, 10, 1, 37, tzinfo=my_tz)
    print(f"{tz_aware_dt = }")
    print(f"{tz_aware_dt.tzname() = }")
    print("-" * 35)

    # 2. Giving a name to the timezone and retrieving it
    my_tz = timezone(timedelta(hours=1), "CET")
    tz_aware_dt = datetime(2026, 12, 20, 10, 1, 37, tzinfo=my_tz)
    print(f"{tz_aware_dt = }")
    print(f"{tz_aware_dt.tzname() = }")
    print("-" * 35)

    # 3. Using ZoneInfo instead so that it adjusts the timedelta automatically
    # a) winter time, 1 hour ahead of UTC
    dt = datetime(
        2026, 1, 20, 10, tzinfo=ZoneInfo("Europe/Madrid")
    )  # +01:00 CET
    print(f"{dt = }")
    print(f"{dt.isoformat() = }")
    print(f"{dt.tzname() = }")

    # b) summer time, DST, 2 hours ahead of UTC
    dt = datetime(
        2026,
        7,
        20,
        10,
        tzinfo=ZoneInfo("Europe/Madrid"),
    )  # +02:00 CEST
    print(f"{dt = }")
    print(f"{dt.isoformat() = }")
    print(f"{dt.tzname() = }")

    print("=" * 50)


if __name__ == "__main__":
    main()
