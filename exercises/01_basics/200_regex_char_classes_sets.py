"""Illustrate the basics of character classes and character sets."""

import re

TEST_STR = "#1$wm_ M\t"


def main() -> None:
    """Application entry point."""
    # 1. "\d" => any decimal digit
    assert re.findall(r"\d", TEST_STR) == ["1"]
    print(f"{re.findall(r"\d", TEST_STR) = }")
    print("-" * 35)

    # 2. "\D" => any non decimal digit
    assert re.findall(r"\D", TEST_STR) == [
        "#",
        "$",
        "w",
        "m",
        "_",
        " ",
        "M",
        "\t",
    ]
    print(f"{re.findall(r"\D", TEST_STR) = }")
    print("-" * 35)

    # 3. "\s" => any whitespace char (spc, \t, \n, \r, \f, ...)
    assert re.findall(r"\s", TEST_STR) == [" ", "\t"]
    print(f"{re.findall(r"\s", TEST_STR) = }")
    print("-" * 35)

    # 4. "\S" => any non-whitespace char (not spc, \t, \n, \r, \f, ...)
    assert re.findall(r"\S", TEST_STR) == ["#", "1", "$", "w", "m", "_", "M"]
    print(f"{re.findall(r"\S", TEST_STR) = }")
    print("-" * 35)

    # 5. "\w" => any word char (alphanumeric + underscore)
    assert re.findall(r"\w", TEST_STR) == ["1", "w", "m", "_", "M"]
    print(f"{re.findall(r"\w", TEST_STR) = }")
    print("-" * 35)

    # 6. "\W" => any non word char (not alphanumeric + underscore)
    assert re.findall(r"\W", TEST_STR) == ["#", "$", " ", "\t"]
    print(f"{re.findall(r"\W", TEST_STR) = }")
    print("-" * 35)

    # 7. "." => any char except newline
    assert re.findall(r".", TEST_STR) == [
        "#",
        "1",
        "$",
        "w",
        "m",
        "_",
        " ",
        "M",
        "\t",
    ]
    print(f"{re.findall(r".", TEST_STR) = }")
    print("-" * 35)

    # 8. "[lmn]" => any char in the set {"l", "m", "n"}
    assert re.findall(r"[lmn]", TEST_STR) == ["m"]
    print(f"{re.findall(r"[lmn]", TEST_STR) = }")
    print("-" * 35)

    # 9. "[wm]" => any char in the set {"w", "m"} (not the "wm" sequence)
    assert re.findall(r"[wm]", TEST_STR) == ["w", "m"]
    print(f"{re.findall(r"[wm]", TEST_STR) = }")
    print("-" * 35)

    # 10. The report
    patterns = [r"\d", r"\D", r"\s", r"\S", r"\w", r"\W", ".", "[lmn]", "[wm]"]
    max_len = max(len(p) for p in patterns)
    for p in patterns:
        print(f"{p:{max_len}} ==> {re.findall(p, TEST_STR)}")
    print("=" * 50)

if __name__ == "__main__":
    main()
