"""Illustrates how to create a custom Context Manager with classes."""

from pathlib import Path
from typing import TextIO
lazy from types import TracebackType

OUT_DIR = Path(__file__).parent / "data" / "out" / "tmp"


class MessageWriter:
    """A context manager that opens a file in OUT_DIR for writing.

    Attributes:
        filename: The name of the file where the messages will be written.
    """

    def __init__(self, filename: str) -> None:
        """Initialize the message writer with a filename."""
        print(f">>> __init__({filename = })")
        self.filename = filename
        # Set in __enter__, None until then
        self._file: TextIO | None = None

    def __enter__(self) -> TextIO:
        """Open the file for writing and return it."""
        print(f">>> __enter__; {self.filename = }")
        self._file = (OUT_DIR / self.filename).open("w")
        return self._file

    def __exit__(
        self,
        exception_type: type[BaseException] | None,
        exception_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Close the file if initialized and print the value of the params.

        Doesn't suppress exceptions.
        """
        print(f">>> __exit__; {self.filename = }")
        if self._file is not None:
            self._file.close()
        print(f">>> {exception_type = }")
        print(f">>> {exception_value = }")
        print(f">>> {traceback = }")


def main() -> None:
    """Application entry point."""
    with MessageWriter("messages.txt") as xfile:
        xfile.write("Hello, world!")


if __name__ == "__main__":
    main()
