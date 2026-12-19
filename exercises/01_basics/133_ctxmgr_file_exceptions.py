"""Introduces the with statement to control file exceptions."""

from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
OUT_DIR = DATA_DIR / "out" / "133_ctxmgr_file_exceptions"


def write_file_no_exception_control() -> None:
    """Open a file to write a string closing the file afterwards.

    This version includes no exception logic at all: if an exception is raised,
    the file won't be properly closed!
    """
    file_path = OUT_DIR / "file0.txt"
    f = file_path.open("w")
    f.write("No exceptions!")
    f.close()


def write_file_exception_control() -> None:
    """Open a file to write a string closing the file afterwards.

    This version includes exception logic manually baked in.
    While this is much better because in case of exception, the file will
    be closed, and the code is ugly. It's also error prone, as you might end up
    putting the open() in the try (which will be unbounded if raises), or you
    might forget to close the file in the finally section.
    """
    file_path = OUT_DIR / "file1.txt"
    f = file_path.open("w")
    try:
        f.write("Now with exceptions!")
    finally:
        f.close()


def write_file_using_with() -> None:
    """Open a file to write a string closing the file afterwards.

    This version uses `with` to handle error situations.
    This is the safest, cleanest, and most idiomatic version. There's not
    only invisible exception handling baked in, but you don't
    need to close the file either.
    """
    file_path = OUT_DIR / "file2.txt"
    with file_path.open("w") as f:
        f.write("Using with!")


def main() -> None:
    """Application entry point."""
    # 1. Write a file without adding any exception control logic
    write_file_no_exception_control()

    # 2. Write a file with exception logic baked in
    write_file_exception_control()

    # 3. Write a file using with
    write_file_using_with()


if __name__ == "__main__":
    main()
