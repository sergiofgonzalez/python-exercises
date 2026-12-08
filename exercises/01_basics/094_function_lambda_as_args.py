"""Illustrates how to use lambdas as arguments to functions."""

from pprint import pprint
from typing import NamedTuple


class Task(NamedTuple):
    """Model for a task."""

    title: str
    description: str
    urgency: int


tasks = [
    Task("Homework", "Physics and math", 5),
    Task("Laundry", "Wash clothes", 3),
    Task("Museum", "Egypt exhibit", 4),
    Task("Toaster", "Clean the toaster", 2),
    Task("Camera", "Export photos", 4),
    Task("Floor", "Mop the floor", 3),
    Task("Internet", "Upgrade plan", 5),
    Task("Utility", "Pay bills", 5),
]


def main() -> None:
    """Application entry point."""
    # get the list sorted by urgency, in reverse order
    by_urgency_desc = sorted(
        tasks, key=lambda task: task.urgency, reverse=True
    )
    pprint(by_urgency_desc)


if __name__ == "__main__":
    main()
