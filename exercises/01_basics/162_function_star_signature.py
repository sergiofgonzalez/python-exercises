"""Illustrates the use of `*` in function signatures.

It's common for functions, such as `sort()` to have signatures like:

def sort(*, key=None, reverse=False)

The `*` dictates that all the arguments following the asterisk should be named
forcing the caller to do `sort(reverse=True)` instead of `sort(True)`.
"""

from dataclasses import dataclass, field
from enum import StrEnum


class TaskStatus(StrEnum):
    """The status of a task."""

    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Task:
    """A task.

    Attributes:
        title: The task's title.
        description: The task's long description.
        urgency: The tasks's urgency. The lower, the more priority.
        status: The tasks's status. Initially set to "pending"
        completion_note: The tasks's completion note. Set when finished.
    """

    title: str
    description: str
    urgency: int
    status: TaskStatus = field(init=False, default=TaskStatus.PENDING)
    completion_note: str = field(init=False, default="")


def complete_task(task: Task, *, note: str = "") -> None:
    """Complete a task optionally setting a completion note."""
    task.status = TaskStatus.COMPLETED
    task.completion_note = note


def main() -> None:
    """Application entry point."""
    # 1. using sort assuming it would allow positional params
    nums = [2, 3, 1]
    try:
        # pyrefly: ignore[no-matching-overload]
        nums.sort(None, True)  # noqa: FBT003
    except Exception as e:  # noqa: BLE001
        print(f"Expected: {e} ({type(e).__name__})")
    print("-" * 35)

    # 2. it works well without parameters (i.e., you don't need to supply the
    # ones with default values after the asterisk)
    nums.sort()
    assert nums == [1, 2, 3]
    print("-" * 35)

    # 3. when using parameters, it must be named
    nums.sort(reverse=True)
    assert nums == [3, 2, 1]
    print("-" * 35)

    # 4. using a function I've defined with `*` in the signature
    prepare_dinner = Task("dinner", "prepare dinner", urgency=2)
    print(f"Before: {prepare_dinner = }")
    complete_task(prepare_dinner, note="tasted it and it's delicious")
    print(f"After: {prepare_dinner = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
