r"""Illustrate how to use named groups (?P<group_name>pattern) in regex.

e.g., r"(\d+)" can define a named group "number" with r"(?P<number>\d+)", then
you can use `match.group(<group_name>)` instead of its index.
"""

import re
from pprint import pprint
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
    # 1. Go through the data, parsing valid records and printing a report
    # For parsing, the most direct way is using named groups in the pattern
    lines = DATA.splitlines()
    pattern = (
        r"(?P<task_id>\d+), "
        r"(?P<task_title>[\w ]+); "
        r"(?P<task_description>.+)"
    )
    for line in lines:
        if match := re.fullmatch(pattern, line):
            print(
                f"Matched:  {match.group('task_id')}, "
                f"{match.group('task_title')}, "
                f"{match.group('task_description')}"
            )
        else:
            print(f"No Match: {line}")
    print("-" * 35)

    # 2. Accumulate the valid records as Task instances, and the invalid ones
    # in two lists
    valid_records = []
    invalid_records = []
    for line in lines:
        if match := re.fullmatch(pattern, line):
            valid_records.append(
                Task(
                    int(match.group("task_id")),
                    match.group("task_title"),
                    match.group("task_description"),
                )
            )
        else:
            invalid_records.append(line)

    print(f"{' valid records ':~^50}")
    pprint(valid_records)
    print()

    print(f"{' invalid records ':~^50}")
    pprint(invalid_records)
    print()
    print("-" * 35)

    # 3. Bonus: match["name"] is a shorthand for match.group("name") and
    # readability improves
    for line in lines:
        if match := re.fullmatch(pattern, line):
            print(
                f"Matched:  {match['task_id']}, "
                f"{match['task_title']}, "
                f"{match['task_description']}"
            )
        else:
            print(f"No Match: {line}")
    print("=" * 50)


if __name__ == "__main__":
    main()
