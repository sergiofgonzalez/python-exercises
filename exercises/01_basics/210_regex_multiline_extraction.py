"""Extract data from multiple lines using regular expressions."""

import re
import sys
from typing import NamedTuple

DATA = """101, Homework; Complete physics and math
some random nonsense
102, Laundry; Wash all the clothes today
54, random; record
103, Museum; All about Egypt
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
    # 1. Regular expression that identifies valid records
    pattern = r"\d+, \w+; .+"
    lines = DATA.splitlines()
    valid_lines = [lines[i] for i in [0, 2, 3, 4, 5]]
    if all(re.fullmatch(pattern, valid_line) for valid_line in valid_lines):
        print(f"Pattern '{pattern}' is good for all valid records")
    else:
        sys.exit(f"Pattern '{pattern}' didn't work for valid records")
    invalid_lines = [lines[i] for i in [1, 6]]
    if any(
        re.fullmatch(pattern, invalid_line) for invalid_line in invalid_lines
    ):
        sys.exit(f"Pattern '{pattern}' matched some invalid records")
    else:
        print(f"Pattern '{pattern}' didn't match any invalid record")
    print("-" * 35)

    # 2. Go through the data parsing valid records and printing a report
    # For parsing, the most direct way is using groups in the pattern
    pattern = r"(\d+), (\w+); (.+)"
    for line in lines:
        if match := re.fullmatch(pattern, line):
            task_id, task_title, task_description = match.groups()
            print(
                f"Matched:  {task_id=!r}, {task_title=!r}, "
                f"{task_description=!r}"
            )
        else:
            print(f"No Match: {line}")
    print("-" * 35)

    # 3. Enhancing the previous snippet to return a list of Task NamedTuples
    # (no additional regex here)
    tasks = []
    for line in lines:
        if match := re.fullmatch(pattern, line):
            task_id, task_title, task_description = match.groups()
            tasks.append(Task(int(task_id), task_title, task_description))
    print(f"{tasks = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
