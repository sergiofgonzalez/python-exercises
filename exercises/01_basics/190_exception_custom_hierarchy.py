"""Illustrate how to create a custom exception hierarchy."""


class MyCustomError(Exception):
    """Base error class for my custom errors in this program."""


class MyFileExtensionError(MyCustomError):
    """Signal a file extension related error.

    Attributes:
        file_path: The path of the file on which the error was found.
    """

    def __init__(self, file_path: str) -> None:
        """Initialize an instance of the error."""
        super().__init__(file_path)
        self.file_path = file_path

    def __str__(self) -> str:
        """Return a user-level representation of the error."""
        return f"The file {self.file_path!r} is not a valid CSV file"


def main() -> None:
    """Application entry point."""
    # Checking MyFileExtensionError behavior
    try:
        raise MyFileExtensionError(file_path="log.txt")  # noqa: TRY301
    except MyFileExtensionError as e:
        print(f"{e} (type: {type(e).__name__})")

    print("=" * 50)


if __name__ == "__main__":
    main()
