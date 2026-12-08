"""Illustrates Python 3.4 t-strings capabilities."""

import html
import logging
from pprint import pprint
from string import Formatter
from string import Template as OldTemplate
from string.templatelib import Interpolation, Template
from typing import Any, Literal

logging.basicConfig(level=logging.INFO, format="%(message)s")


def part_1_refreshing_concepts() -> None:
    """Refreshing existing related concepts."""
    # 1. Refreshing f-string concepts
    name = "Alice"
    day = "Tuesday"
    value = 123.456
    f_str = f"Hello, {name}! Happy {day}! You've earned {value:.2f} credits."
    print(f_str)
    print("-" * 35)

    # 2. Refreshing string.Template class
    template = OldTemplate("Hello $name! Happy $day!")
    result_str = template.substitute(name="Alice", day="Tuesday")
    print(template)
    print(result_str)
    # using a dict is also allowed
    result_str = template.substitute({"name": "Alice", "day": "Tuesday"})
    print(result_str)
    print("-" * 35)

    # 3. Refresing string.Formatter.parse()
    template = "The temp in {city!r} is {temp:.2f}"
    print(f"{template=}")
    for text, field, format_spec, conversion in Formatter().parse(template):
        print(f"{text=}; {field=}; {format_spec=}; {conversion=}")
    print("=" * 50)


def part_2_t_string_basics() -> None:
    """Illustrates t-strings basic concepts."""
    # Hello, t-strings!
    name = "Alice"
    day = "Tuesday"
    t_str = t"Hello, {name}! Happy {day}!"
    print(repr(t_str))
    print(t_str)
    pprint(t_str)

    t_str = t"""This is another t-string crafted for {name}
    defined across multiple lines on a {day} morning.
    """
    pprint(t_str)
    print("=" * 50)


def part_3_t_string_template() -> None:
    """Illustrate the basics string.templatelib.Template and its components."""
    template_str = t"Hello, {input('Enter your name: ')} 👋 Welcome back!"
    pprint(template_str)
    print(
        f"{template_str.interpolations=}",
    )  # -> content of specific replacement field
    print(
        f"{template_str.strings=}",
    )  # -> static string components of the t-string
    print(f"{template_str.values=}")  # -> input values
    print("-" * 35)

    name = "Bob"
    site = "Luengos"
    template_str = t"Hello, {name}! Welcome to {site}!"
    print(
        f"{template_str.interpolations=}",
    )  # -> content of specific replacement field
    print(
        f"{template_str.strings=}",
    )  # -> static string components of the t-string
    print(f"{template_str.values=}")  # -> input values
    print("-" * 35)

    # Python uses "" as boundary between fields
    print(t"{1}".strings)
    print(t"{1}{2}".strings)
    print(t"{1}{2}{3}".strings)
    print("-" * 35)

    # All Template attributes (interpolations, strings, values) are read-only
    name = "Charlie"
    day = "Tuesday"
    template_str = t"Hello, {name}! Happy {day}"
    print(f"{template_str.strings=}")
    try:
        # pyrefly: ignore[unsupported-operation]
        template_str.strings[1] = " - Happy "
    except TypeError as e:
        print(f"Expected error: {e}")

    print("=" * 80)


def part_4_t_string_interpolations() -> None:
    """Illustrates the usage of the Interpolation class and its attributes."""
    # 6. Interpolations
    # iterating over interpolation's .expression
    a, b = 4, 2
    t_str = t"Is {a} divisible by {b}? {b != 0 and a % b == 0}"
    pprint(t_str)
    for i, interpolation in enumerate(t_str.interpolations):
        # expression holds the input expression
        print(f"Interpolation {i} expression: {interpolation.expression}")
    print("-" * 35)

    # having a look at .value
    width = 2
    length = 4
    t_str = t"The area of the rectangle is {width * length} cm²"
    for i, interpolation in enumerate(t_str.interpolations):
        # value holds the value resulting from the expression
        print(
            f"Interpolation {i}:\n"
            f">>> {interpolation.expression=}\n"
            f">>> {interpolation.value=}",
        )
    print("-" * 35)

    # examining .conversion
    t_str = t"{42!r}"
    for i, interpolation in enumerate(t_str.interpolations):
        # conversion holds whether the string holds !r, !s, or !a
        print(
            f"Interpolation {i}:\n"
            f">>> {interpolation.expression=}\n"
            f">>> {interpolation.value=}\n"
            f">>> {interpolation.conversion=}",
        )
    t_str = t"{'café'!a}"
    for i, interpolation in enumerate(t_str.interpolations):
        # conversion holds whether the string holds !r, !s, or !a
        print(
            f"Interpolation {i}:\n"
            f">>> {interpolation.expression=}\n"
            f">>> {interpolation.value=}\n"
            f">>> {interpolation.conversion=}",
        )
    print("-" * 35)

    # examining format_spec
    balance = 1234.5678
    t_str = t"Balance: {balance:.4f}"
    for i, interpolation in enumerate(t_str.interpolations):
        # format_spec attribute holds the format specifier used
        print(
            f"Interpolation {i}:\n"
            f">>> {interpolation.expression=}\n"
            f">>> {interpolation.value=}\n"
            f">>> {interpolation.conversion=}\n"
            f">>> {interpolation.format_spec=}",
        )
    print("=" * 50)


def part_5_t_string_processing_basics() -> None:
    """Illustrates the basics of t-string processing."""
    name = "Alice"
    site = "Hospital"
    t_str = t"Hello, {name}! Welcome to the {site}!"
    # pure iteration
    for i, item in enumerate(t_str):
        print(f"{i}: {item!r} (type: {type(item).__name__})")
    print("-" * 35)

    # differentiating strings from Interpolations
    for i, item in enumerate(t_str):
        if isinstance(item, str):
            print(f"{i}: string: {item!r}")
        else:
            print(f"{i}: interpolation: {item!r}")
    print("-" * 35)

    # you can also iterate over the strs or interpolations
    print("-- strings")
    for i, s in enumerate(t_str.strings):
        print(f"{i}: {s!r}")
    print("-- interpolations")
    for i, interpolation in enumerate(t_str.interpolations):
        print(f"{i}: {interpolation!r}")
    # ...and values
    print("-- values")
    for i, value in enumerate(t_str.values):
        print(f"{i}: {value!r}")
    print("-" * 35)

    # but values are also available in the corresponding interpolation
    for i, interpolation in enumerate(t_str.interpolations):
        print(f"{i}: {interpolation.value!r}")
    print("=" * 50)


def part_6_t_string_example_strings() -> None:
    """Creating a report using t-strings."""
    debit = 300.4344
    credit = 450.5676
    balance = credit - debit
    t_str = t"Credit: {credit:.2f}, Debit: {debit:.2f}, Balance: {balance:.2f}"
    print(t_str)
    print("-" * 35)

    def build_report(template: Template) -> str:
        """Builds and prints a report from a template."""
        if not isinstance(template, Template):
            msg = f"expected Template but got {type(template).__name__}"
            raise TypeError(msg)
        report_parts = ["Account Report:"]
        for item in template:
            if isinstance(item, str):
                report_parts.append(item.strip(", ").upper())
            else:
                report_parts.append(f"> ${item.value:{item.format_spec}}")
        return "\n".join(report_parts)

    report = build_report(t_str)
    print(report)
    print("-" * 35)

    # same but using structural pattern matching
    def build_report_v2(template: Template) -> str:
        """Builds and prints a report from a template."""
        if not isinstance(template, Template):
            msg = f"expected Template but got {type(template).__name__}"
            raise TypeError(msg)
        report_parts = ["Account Report:"]

        for item in template:
            match item:
                case str() as item_str:
                    report_parts.append(item_str.strip(", ").upper())

                case Interpolation() as item_interpolation:
                    report_parts.append(
                        f"> ${item_interpolation.value:{item_interpolation.format_spec}}",  # noqa: E501
                    )

        return "\n".join(report_parts)

    report = build_report_v2(t_str)
    print(report)

    print("=" * 50)


def part_7_t_string_misc_features() -> None:
    """Illustrates misc t-string features."""
    # explicit t-string concatenation
    var1 = "Hello"
    t_str_1 = t"first: {var1}"
    var2 = "World"
    t_str_2 = t"second: {var2}"
    t_str = t_str_1 + t_str_2
    pprint(t_str)
    print("-" * 35)

    # concatenating a t-string and a string was supposed to work but it fails
    t_str = t"Hi, I'm a t-string: {var1}"
    s = "Hi, I'm a regular string"
    try:
        # pyrefly: ignore[unsupported-operation]
        t_str = t_str + s
    except TypeError as e:
        print(f"Expected exception: {e} ({type(e).__name__})")

    try:
        # pyrefly: ignore[unsupported-operation]
        t_str = t"Hello, {var1}!" + " again"
    except TypeError as e:
        print(f"Expected exception: {e} ({type(e).__name__})")
    print("-" * 35)

    # implicit concatenation works with t-strings
    t_str = (
        t"this is a long t-string with a single {var1}"
        t"this is a long t-string with another single {var2}"
    )

    # t-strings support the self-documenting syntax
    x = 1
    y = 2
    t_str = t"{x = }; {y = }"
    pprint(t_str)
    print("-" * 35)

    # raw strings are also supported
    t_str_path = rt"C:\Users\Alice"
    pprint(t_str_path)
    t_str_regex = rt"\d+"
    pprint(t_str_regex)

    # t-strings support embedding one t-string into another one
    value = 42
    t_str = t"A t-string embedding another one: {t'{value}'}"
    pprint(t_str)
    print("=" * 80)


def part_8_t_string_lazy_evaluation() -> None:
    """Technique for lazy evaluation of t-strings."""

    def lazy_greeting_template(name: str, day: str) -> Template:
        """Return a t-string."""
        return t"Hello, {name}. Happy {day}!"

    name = "Alice"
    day = "Thursday"
    t_str = t"Hello, {name}. Happy {day}!"  # eagerly evaluated
    pprint(t_str)

    # lazily evaluated
    t_str = lazy_greeting_template("Bob", "Friday")
    pprint(t_str)

    print("=" * 50)


def part_9_t_string_to_string() -> None:
    """Illustrate how to transform a t-string into a string."""

    def to_string(t_str: Template) -> str:
        """Return the str representing the given t_str."""

        def convert(
            s: object,
            conversion: Literal["a", "r", "s"] | None,
        ) -> object:
            """Converts a given string using the conversion given."""
            if conversion is None:
                return s
            conversion_funcs = {
                "a": ascii,
                "r": repr,
                "s": str,
            }
            return conversion_funcs[conversion](s)

        result_str = []
        for item in t_str:
            match item:
                case str(text):
                    result_str.append(text)
                case Interpolation(value, _, conversion, format_spec):
                    value = convert(value, conversion)
                    formatted_value = f"{value:{format_spec}}"
                    result_str.append(formatted_value)
        return "".join(result_str)

    price = 234.8765
    t_str = t"The price is ${price:.2f}"
    s = to_string(t_str)
    print(f"{s = }")
    assert to_string(t_str) == "The price is $234.88"
    print("-" * 35)

    header = "Report"
    t_str = t"{header:=^20}"
    s = to_string(t_str)
    print(f"{s = }")
    assert to_string(t"{header:=^20}") == "=======Report======="
    print("-" * 35)

    beverage = "café"
    t_str = t"{beverage!a}"
    s = to_string(t_str)
    print(f"{s = }")
    assert to_string(t_str) == f"{beverage!a}"
    print("=" * 50)


def part_10_t_string_sanitizing_sql() -> None:
    """Illustrates how to sanitize SQL queries with t-strings."""

    # SQL injection example
    def select_student_info(username: str) -> str:
        """Get student information from the DB given the student's username.

        This version is vulnerable to SQL injection.
        """
        return f"SELECT *  FROM students WHERE name = '{username}'"  # noqa: S608

    print(select_student_info("jane"))  # OK
    print(select_student_info("'; DROP TABLE students;--"))
    print("=" * 35)

    # Sanitized SQL with t-strings
    def sanitized_sql(t_str: Template) -> tuple[str, tuple[Any]]:
        """Sanitize the SQL query given as a t-string."""
        if not isinstance(t_str, Template):
            msg = f"Expected Template but got {type(t_str).__name__}"
            raise TypeError(msg)
        query_parts = []
        query_params = []
        for item in t_str:
            match item:
                case str() as text:
                    query_parts.append(text)
                case Interpolation() as interpolation:
                    query_parts.append("?")
                    query_params.append(interpolation.value)
        query_str = "".join(query_parts)
        return query_str, tuple(query_params)

    username = "jane"
    query = t"SELECT * FROM students WHERE name = {username}"
    print(sanitized_sql(query))

    username = "'; DROP TABLE students;--"
    query = t"SELECT * FROM students WHERE name = {username}"
    print(sanitized_sql(query))
    print("=" * 50)


def part_11_t_string_escaping_html() -> None:
    """Illustrates how to escape HTML with t-strings."""

    # unsafe HTML processing
    def generate_html(username: str) -> str:
        """Returns an HTML greeting for the user (unsafe)."""
        return f"<p>Hello, {username}</p>"

    print(generate_html("Alice"))
    print(generate_html("<script>alert('Hi!')</script>"))
    print("-" * 35)

    # safe HTML processing
    def generate_safe_html(t_str: Template) -> str:
        if not isinstance(t_str, Template):
            msg = f"Expected Template but got {type(t_str).__name__}"
            raise TypeError(msg)
        html_parts = []
        for item in t_str:
            if isinstance(item, str):
                html_parts.append(item)
            else:
                html_parts.append(html.escape(item.value))
        return "".join(html_parts)

    username = "Alice"
    print(generate_safe_html(t"<p>Hello, {username}</p>"))

    username = "<script>alert('Hi')</script>"
    print(generate_safe_html(t"<p>Hi, {username}!</p>"))
    print("=" * 50)


def part_12_t_string_structured_logging() -> None:
    """Illustrates how to approach structured logging with t-strings."""
    # logging shakedown
    logging.info("Hello, world!")  # noqa: LOG015
    print("-" * 35)

    class TemplateMessage:
        def __init__(self, template: Template) -> None:
            """Template Message initializer method."""
            self.template = template

        @property
        def message(self) -> str:
            """Return the message within the TemplateMessage instance."""
            message_parts = []
            for item in self.template:
                match item:
                    case str(text):
                        message_parts.append(text)
                    case Interpolation(value):
                        message_parts.append(str(value))
            return "".join(message_parts)

        @property
        def values_dict(self) -> dict[str, Any]:
            """Return the message expressions as a dict."""
            expressions_dict = {}
            for item in self.template:
                if isinstance(item, Interpolation):
                    expressions_dict[item.expression] = item.value
            return expressions_dict

        def __str__(self) -> str:
            """User-level representation of the TemplateMessage."""
            return f"{self.message} >>> {self.values_dict}"

    action = "refund"
    amount = 7
    item = "keyboard"
    t = TemplateMessage(t"Process {action}: {amount:.2f} {item}")
    logging.info(t)  # noqa: LOG015
    print("=" * 50)


def main() -> None:
    """Application entry point."""
    part_1_refreshing_concepts()
    print()

    part_2_t_string_basics()
    print()

    part_3_t_string_template()
    print()

    part_4_t_string_interpolations()
    print()

    part_5_t_string_processing_basics()
    print()

    part_6_t_string_example_strings()
    print()

    part_7_t_string_misc_features()
    print()

    part_8_t_string_lazy_evaluation()
    print()

    part_9_t_string_to_string()
    print()

    part_10_t_string_sanitizing_sql()
    print()

    part_11_t_string_escaping_html()
    print()

    part_12_t_string_structured_logging()
    print()


if __name__ == "__main__":
    main()
