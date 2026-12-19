"""Illustrates how to use Optional."""


def foo(*, flag: bool | None = None) -> None:
    """Print the function name and the argument received."""
    print(f">>> foo({flag = })")


def main() -> None:
    """Application entry point."""
    foo()
    foo(flag=False)
    foo(flag=True)
    print("=" * 50)

if __name__ == "__main__":
    main()
