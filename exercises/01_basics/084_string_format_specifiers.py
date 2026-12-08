"""Illustrates how to apply format specifiers in f-strings."""

task_ids = [1, 2, 3, 99999]
task_names = ["Do homework", "Laundry", "Pay bills", "012345678901"]
task_urgencies = [5, 3, 4, 999]


def print_formatted_records(fmt: str) -> None:
    """Prints the records using the given format specifier."""
    print(f"{'Task ID':{fmt}} {'Task Name':{fmt}} {'Urgency':{fmt}}")
    for task_id, task_name, task_urgency in zip(
        task_ids, task_names, task_urgencies, strict=True
    ):
        print(f"{task_id:{fmt}} {task_name:{fmt}} {task_urgency:{fmt}}")


def main() -> None:
    """Application entry point."""
    # 1. Simple report (no function)
    print("task_id  task_name    task_urgency")
    for task_id, task_name, task_urgency in zip(
        task_ids, task_names, task_urgencies, strict=True
    ):
        print(f"{task_id:^8} {task_name:<12} {task_urgency:^12}")
    print("-" * 35)

    # 2. using a function that allows you to send the format
    print_formatted_records("*^15")

    print("=" * 50)


if __name__ == "__main__":
    main()
