"""Illustrates gotchas when setting default args for mutable types."""

from dataclasses import dataclass, field
from enum import StrEnum
lazy from types import FunctionType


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


def complete_task(task: Task, group: list[str] = []) -> list[str]:  # noqa: B006
    """Complete a task optionally setting a completion note."""
    task.status = TaskStatus.COMPLETED
    group.append(task.title)
    return group


def complete_task_v2(task: Task, group: list[str] | None = None) -> list[str]:
    """Complete a task optionally setting a completion note."""
    task.status = TaskStatus.COMPLETED
    if group is None:
        group = []
    group.append(task.title)
    return group


def complete_task_v3(
    task: Task, group: tuple[str, ...] = ()
) -> tuple[str, ...]:
    """Complete a task optionally setting a completion note."""
    task.status = TaskStatus.COMPLETED
    group += (task.title,)
    return group


def print_fn_defaults(label: str, func: FunctionType) -> None:
    """Print complete_task.__defaults__ and its memory address."""
    if func.__defaults__ is not None:
        print(
            f">> {label}: {func.__defaults__ = } "
            f"(item 0: {hex(id(func.__defaults__[0]))})"
        )


def main() -> None:
    """Application entry point."""
    # Note that complete_task.__defaults__[0] memory address does not change
    # throughout the program.
    print_fn_defaults("A", complete_task)
    t1 = Task("Homework", "Maths homework", 1)
    t2 = Task("Videogames", "Play GTA VI", urgency=2)
    t3 = Task("Movies", "Watch Lion's den", urgency=3)

    # 1. When not using the default argument everything goes well
    boring_tasks = []
    group1 = complete_task(t1, boring_tasks)
    print(f"Returned group: {group1 = } ({hex(id(group1))})")
    print_fn_defaults("B", complete_task)

    # 2. When using the default argument, the list is instantiated only once...
    group2 = complete_task(t2)
    print(f"Returned group: {group2 = } ({hex(id(group2))})")
    print_fn_defaults("C", complete_task)

    # 3. ... so when invoked again, it doesn't get re-initialized, but instead
    # it is reused.
    # This happens because default values are set when the def statement runs
    # (at import, for a module-level function), and kept on the function
    # object.
    # That is, there's no reset every time the function is invoked
    group3 = complete_task(t3)
    print(f"Returned group: {group3 = } ({hex(id(group3))})")
    print_fn_defaults("D", complete_task)
    print("-" * 35)

    # 4. repeating with v2
    # Now the list is initialized each time the function is called
    print_fn_defaults("A", complete_task_v2)
    group3 = complete_task_v2(t2)
    print(f"Returned group: {group3 = } ({hex(id(group3))})")
    print_fn_defaults("B", complete_task_v2)
    group4 = complete_task_v2(t3)
    print_fn_defaults("C", complete_task_v2)
    print(f"Returned group: {group4 = } ({hex(id(group4))})")
    print("-" * 35)

    # 5. doesn't happen with immutable types
    print_fn_defaults("A", complete_task_v3)
    group5 = complete_task_v3(t2)
    print_fn_defaults("B", complete_task_v3)
    print(f"Returned group: {group5 = } ({hex(id(group5))})")
    group6 = complete_task_v3(t3)
    print_fn_defaults("C", complete_task_v3)
    print(f"Returned group: {group6 = } ({hex(id(group6))})")
    print("=" * 50)


if __name__ == "__main__":
    main()
