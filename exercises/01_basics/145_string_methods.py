"""Exercise a bunch of string methods."""


def main() -> None:  # noqa: PLR0915
    """Application entry point."""
    # 1. Group 1: methods that are applied to a strign and return a new string
    # lower: returns a lowercase version of a string
    s1 = "Hello"
    assert s1.lower() == "hello"
    print(f"{s1.lower() = }")

    # upper: returns an uppercase version of a string
    assert s1.upper() == "HELLO"
    print(f"{s1.upper() = }")

    # title: gets a capitalized version of a string
    t = "once upon a time in the west"
    assert t.title() == "Once Upon A Time In The West"
    print(f"{t.title() = }")

    # replace: replaces a part of a string
    assert s1.replace("ll", "ck") == "Hecko"
    print(f"{s1.replace("ll", "ck") = }")

    # strip: trims whitespace chars from a string
    s2 = "  done!  "
    assert s2.strip() == "done!"
    print(f"{s2.strip() = !r}")

    # You can pass a character to strip it
    assert s2.strip().strip("!") == "done"
    print(f"{s2.strip().strip("!") = !r}")

    # join: Joins strings by the given string
    names = ["Harry", "Mark", "John"]
    assert " and ".join(names) == "Harry and Mark and John"

    print("-" * 35)

    # 2. string methods that return a boolean
    # isalpha: returns True if the string contains only chars and is not empty
    s1 = "Hello"
    assert s1.isalpha()
    print(f"{s1}: {s1.isalpha() = }")

    s2 = "w4r3z"
    assert not s2.isalpha()
    print(f"{s2}: {s2.isalpha() = }")

    s3 = ""
    assert not s3.isalpha()
    print(f"{s3!r}: {s3.isalpha() = }")

    # isalnum: Returns True if the string contains only chars or digits and is
    # not empty
    s1 = "w4r3z"
    assert s1.isalnum()
    print(f"{s1}: {s1.isalnum() = }")

    s2 = "foo bar"
    assert not s2.isalnum()
    print(f"{s2}: {s2.isalnum() = }")

    # isdecimal: Returns True if the string contains digits and is not empty
    s1 = "1234"
    assert s1.isdecimal()
    print(f"{s1}: {s1.isdecimal() = }")

    s2 = "-1234"
    assert not s2.isdecimal()
    print(f"{s2}: {s2.isdecimal() = }")

    s3 = "1.23"
    assert not s3.isdecimal()
    print(f"{s3}: {s3.isdecimal() = }")

    # islower(): Returns True if the string is lowercase
    s1 = "hello"
    assert s1.islower()
    print(f"{s1}: {s1.islower() = }")

    # isupper(): Returns True if the string is uppercase
    s1 = "hello"
    assert not s1.isupper()
    print(f"{s1}: {s1.isupper() = }")

    # startsWith: Returns True if the string start with the given substring
    s1 = "hello"
    assert s1.startswith("hell")
    print(f"{s1}: {s1.startswith("hell") = }")

    # endsWith: Returns True if the string ends with the given substring
    s1 = "hello"
    assert s1.endswith("llo")
    print(f"{s1}: {s1.endswith("llo") = }")

    print("-" * 35)

    # 3. Methods that return an index on the string
    # find: Returns the position of a substring in the string
    s1 = "hello"
    assert s1.find("ll") == 2  # noqa: PLR2004
    assert s1.find("g") == -1
    print(f"{s1}: {s1.find('ll') = }")
    print(f"{s1}: {s1.find('g') = }")
    print("-" * 35)

    # 4. Methods that return a list of strings
    s1 = "Monday, Tuesday, Wednesday, Thursday with Harry, Mark, and John"
    parts = s1.split(" with ")
    assert parts[0] == "Monday, Tuesday, Wednesday, Thursday"
    assert parts[1] == "Harry, Mark, and John"

    print("=" * 50)

if __name__ == "__main__":
    main()
