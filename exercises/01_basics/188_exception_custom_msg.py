"""Illustrate how to use custom messages in built-in exceptions."""

from typing import NamedTuple


class Task(NamedTuple):
    """A ToDo task with a title and an urgency value."""

    title: str
    urgency: int


def process_task_str(text: str) -> Task:
    """Parse the 'title,urgency', and return a Task with those values."""
    title, urgency_str = text.split(",", maxsplit=1)
    try:
        urgency = int(urgency_str)
    except ValueError as e:
        msg = f"Incorrect value for urgency: {urgency_str!r}"
        raise ValueError(msg) from e
    else:
        return Task(title, urgency)


def main() -> None:
    """Application entry point."""
    # Happy path
    task = process_task_str("Laundry,3")
    print(f"{task = }")
    print("-" * 35)

    # Forcing a ValueError
    try:
        process_task_str("Laundry,#3")
    except ValueError as e:
        print(f"{e}")  # uses str(e)
        print(e)  # uses str(e); same as above
        print(type(e))  # prints the class' name (ugly <class '...'>)
        print(type(e).__name__)  # prints the class' friendly name
        print(f"{e.__cause__ = }")  # prints the original error
    print("=" * 50)


if __name__ == "__main__":
    main()
