"""Warm-up strings1: split, join, slicing, rpartition."""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


def initials(full_name: str) -> str:
    """'ada  lovelace' -> 'A.L.' (any amount of whitespace between names)."""
    # initial implementation: works, but not very Pythonic
    parts = full_name.split(" ")
    return ".".join(p[0].upper() for p in parts if p) + "."


def initials_v1(full_name: str) -> str:
    """'ada  lovelace' -> 'A.L.' (any amount of whitespace between names)."""
    # 2nd implementation: split() splits on any run of whitespace (spaces,
    # tabs, newlines) and ignores leading/trailing whitespace, so it never
    # yields empty strings. split(" ") splits on every single space, so
    # repeated or leading/trailing spaces produce empty strings.
    parts = full_name.split()
    return ".".join(p[0].upper() for p in parts) + "."


def reverse_words(sentence: str) -> str:
    """'hello big world' -> 'world big hello'."""
    words = sentence.split(" ")
    words = [w for w in words if w]
    return " ".join(words[::-1])


def reverse_words_v1(sentence: str) -> str:
    """'hello big world' -> 'world big hello'."""
    words = sentence.split()
    return " ".join(words[::-1])


def file_extension(filename: str) -> str:
    """'archive.tar.gz' -> 'gz', 'README' -> ''."""
    file_components = filename.split(".")
    if len(file_components) > 1:
        return file_components[-1]
    return ""


def file_extension_v1(filename: str) -> str:
    """'archive.tar.gz' -> 'gz', 'README' -> ''."""
    # small optimizations
    file_components = filename.rsplit(".", maxsplit=1)
    if len(file_components) == 2:  # noqa: PLR2004
        return file_components[-1]
    return ""


def file_extension_v2(filename: str) -> str:
    """'archive.tar.gz' -> 'gz', 'README' -> ''."""
    # rpartition splits on the last separator and tells you if it was found
    _before_sep_str, sep, after_sep_str = filename.rpartition(".")
    return after_sep_str if sep else ""


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_initials() -> None:
    """Test the initials function."""
    assert initials("ada lovelace") == "A.L."
    assert initials("ada   lovelace") == "A.L."
    assert initials(" grace brewster hopper ") == "G.B.H."


def test_initials_v1() -> None:
    """Test the initials_v1 function."""
    assert initials_v1("ada lovelace") == "A.L."
    assert initials_v1("ada   lovelace") == "A.L."
    assert initials_v1(" grace brewster hopper ") == "G.B.H."


def test_reverse_words() -> None:
    """Test the reverse words function."""
    assert reverse_words("hello big world") == "world big hello"
    assert reverse_words("one") == "one"
    # extra tests when words are separated by more than one space
    assert reverse_words(" hello  big  world  ") == "world big hello"
    assert reverse_words("  one   ") == "one"


def test_reverse_words_v1() -> None:
    """Test the reverse words function."""
    assert reverse_words_v1("hello big world") == "world big hello"
    assert reverse_words_v1("one") == "one"
    # extra tests when words are separated by more than one space
    assert reverse_words_v1(" hello  big  world  ") == "world big hello"
    assert reverse_words_v1("  one   ") == "one"


def test_file_extension() -> None:
    """Test the file extension function."""
    assert file_extension("archive.tar.gz") == "gz"
    assert file_extension("photo.jpg") == "jpg"
    assert file_extension("README") == ""


def test_file_extension_v1() -> None:
    """Test the file extension function."""
    assert file_extension_v1("archive.tar.gz") == "gz"
    assert file_extension_v1("photo.jpg") == "jpg"
    assert file_extension_v1("README") == ""


def test_file_extension_v2() -> None:
    """Test the file extension function."""
    assert file_extension_v2("archive.tar.gz") == "gz"
    assert file_extension_v2("photo.jpg") == "jpg"
    assert file_extension_v2("README") == ""
