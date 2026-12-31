"""Introduce groupdict to deal with named groups in regular expressions."""

import re
from typing import NamedTuple

DATA = """101, Homework; Complete physics and math
some random nonsense
102, Laundry; Wash all the clothes today
54, random; record
103, Museum Visit; All about Egypt
1234, random; record
Another random record"""


class Task(NamedTuple):
    """A task with an id, a title, and a description.

    Attributes:
        id_: The task identifier.
        title: The task title; short string identifying what to do.
        description: The task description; long string with more details.
    """

    id_: int
    title: str
    description: str


def main() -> None:
    """Application entry point."""
    lines = DATA.splitlines()
    pattern = (
        r"(?P<task_id>\d+), "
        r"(?P<task_title>[\w ]+); "
        r"(?P<task_description>.+)"
    )
    # 1. This scenario could've been resolved with the shorthand match['name']
    # instead of using groupdict
    for line in lines:
        if match := re.fullmatch(pattern, line):
            groups_dict = match.groupdict()
            # using dict.get() to show it is a dict
            print(
                f"Matched:  {groups_dict.get('task_id')}, "
                f"{groups_dict.get('task_title')}, "
                f"{groups_dict.get('task_description')}"
            )
        else:
            print(f"No Match: {line}")
    print("-" * 35)

    # 2. But groupdict() will come in handy when you need to deal with the
    # dict as a whole, rather than individual fields.
    pattern = (
        r"(?P<id_>\d+), "
        r"(?P<title>[\w ]+); "
        r"(?P<description>.+)"
    )
    for line in lines:
        if match := re.fullmatch(pattern, line):
            groups_dict = match.groupdict()
            # We need to update "id_" value to convert it into an int
            groups_dict = groups_dict | {"id_": int(groups_dict["id_"])}
            # a dict has one value type for all keys, so the checker can't see
            # that id_ is now an int.
            # pyrefly: ignore[bad-argument-type]
            print(Task(**groups_dict))
        else:
            print(f"No Match: {line}")

    print("=" * 50)


if __name__ == "__main__":
    main()
