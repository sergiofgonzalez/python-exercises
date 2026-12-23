"""Illustrates how to emulate constants with enums."""

from enum import Enum
from typing import Final


class Constants(Enum):
    """WIDTH and HEIGHT constants."""

    WIDTH = 1024
    HEIGHT = 768


SCREEN_WIDTH = 1024
SCREEN_HEIGHT: Final = 768


def update_screen_width(new_val: int) -> None:
    """Illustrate that uppercase vars are not constants (it's only a warn)."""
    global SCREEN_WIDTH  # noqa: PLW0603
    SCREEN_WIDTH = new_val


def update_screen_height(new_val: int) -> None:
    """Illustrate that uppercase vars annotated with Final behave better."""
    # global SCREEN_HEIGHT  # noqa: ERA001, PLW0603, RUF100
    # SCREEN_HEIGHT = new_val # Cannot assign because it's marked as Final  # noqa: ERA001
    # uncomment the lines above to see the errors


def main() -> None:
    """Application entry point."""
    # 1. Print the value of the constants
    print(f"{Constants.WIDTH.value = }")
    print(f"{Constants.HEIGHT.value = }")
    print("-" * 35)

    # 2. You can't change the values
    try:
        # pyrefly: ignore[bad-assignment]
        Constants.WIDTH = 640
    except Exception as e:  # noqa: BLE001
        print(f"Expected exception: {e} ({type(e).__name__})")

    # 3. DX rating
    # Using enums is safer by far than using plain constants,
    print(f"Before: {SCREEN_WIDTH}")
    update_screen_width(480)
    print(f"After: {SCREEN_WIDTH}")

    # but you have to remember to always use value to get the value assigned
    # to a member, which is a bit of a pain
    screen_width = Constants.WIDTH.value
    print(f"{screen_width = }")

    # Since Python 3.8 (so a long time ago, but I didn't know it) you can use
    # Final as the type hint for constants... that tilts the solution towards
    # plain uppercase constants when the values are unrelated (e.g., Constants
    # as an enum is a bit of code smell).
    # Conversely, grouping related constant values in an Enum (e.g., for
    # States, as in ENABLED, DISABLED, etc.) is the best practice.


if __name__ == "__main__":
    main()
