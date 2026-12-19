"""Illustrates how to define type aliases."""

# Type alias
type NestedList = list[list[str]]


def main() -> None:
    """Application entry point."""
    my_super_list: NestedList = [["1", "2", "3"], ["a", "b", "c"]]
    print(f"{my_super_list = } ({type(my_super_list).__name__})")
    print("=" * 50)


if __name__ == "__main__":
    main()
