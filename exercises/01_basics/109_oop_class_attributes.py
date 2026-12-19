"""Illustrate how to declare class attributes (static properties)."""


class MyClass:
    """A sample class to illustrate class attributes.

    Attributes:
        class_name: Class attribute. The class's name, captured with
            `__qualname__` while the class body runs.
        num_instances: Class attribute. How many instances have been created;
            shared by every instance.
        label: The label given to this instance.
    """

    class_name = __qualname__
    num_instances = 0

    def __init__(self, label: str) -> None:
        """Initialize MyClass instance with a label."""
        self.label = label
        MyClass.num_instances += 1

    def __repr__(self) -> str:
        """Return the developer-facing representation of the instance."""
        class_name = type(self).__name__
        fields = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{class_name}({fields})"


def main() -> None:
    """Application entry point."""
    # 1. create an instance
    i_1 = MyClass("first")
    print(f"{i_1 = }")
    print(f"{MyClass.num_instances = }")
    print("-" * 35)

    # 2. create multiple instance
    [MyClass(f"loop_{i}") for i in range(4)]
    print(
        f"A total of {MyClass.num_instances} of "
        f"{MyClass.class_name} instance were created.",
    )


if __name__ == "__main__":
    main()
