"""Illustrates how to combine two lists into a dict."""


def main() -> None:
    """Application entry point."""
    ids = [101, 102, 103]
    tasks = ["Laundry", "Homework", "Soccer"]

    # 1. using a dict generator
    combined_dict = {id: task for id, task in zip(ids, tasks, strict=False)}  # noqa: A001, C416
    assert combined_dict == {
        101: "Laundry",
        102: "Homework",
        103: "Soccer",
    }
    print("-" * 35)

    # 2. using an alternative, more idiomatic implementation
    combined_dict = dict(zip(ids, tasks, strict=False))
    assert combined_dict == {
        101: "Laundry",
        102: "Homework",
        103: "Soccer",
    }
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
