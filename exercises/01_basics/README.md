# Misc Python Exercises: 01 - The Basics
> a project with assorted basic Python exercises of different nature and complexity

See [TOC.md](TOC.md) for the exercises grouped by section.

## 010: Hello, Python

Create a hello, world Python project to make sure that you have your environment correctly created by creating a hello world program using `uv`. Configure the project to use the latest stable Python version (e.g., 3.13.3 at the time of writing).

### Solution

Create a minimal project (plain `uv init` scaffolds more than needed):

```zsh
uv init --bare exercises
```

This creates only `pyproject.toml`. Then add `010_hello_python.py`.

#### Tooling

- **Ruff** (lint + format): `uv add --dev ruff`. Install the Ruff VS Code extension, set it as the default formatter, and enable format on save. `pyproject.toml` uses `select = ["ALL"]` with the Google docstring convention.
- **Pyrefly** (type checking): `uv add --dev pyrefly` and its VS Code extension. `uv run pyrefly init` adds a `[tool.pyrefly]` section to `pyproject.toml`.
- **Even Better TOML**: VS Code extension for editing `pyproject.toml`.

## 011: Hello, Pyrefly

Pyrefly is Meta's new static type checker, used for all the exercises. Install it with:

```zsh
uv add --dev pyrefly
```

1. Write a function `average()` that takes a list of ints or floats and returns their average. It must raise a `ValueError` if the list is empty.
2. Annotate it with type hints and call it with `["a", "b", "c"]`. Run the program, then run `uv run pyrefly check 011_hello_pyrefly.py`. What's the difference?
3. Write a function `maximum()` that returns the largest of the given numbers, without type hints. Call it with a list of numbers and run `uv run pyrefly infer 011_hello_pyrefly.py`. What happens if you run it without calling the function first?
4. Write a function `minimum()` and annotate it by hand using `Collection` instead of `list`.
5. Call the three functions with a set or tuple instead of a list, run `pyrefly check`, and report the results.
6. Write a function `count()` that returns the number of values passed that are not zero or `None`. For example, `count([1, 0, None, 4])` returns `2`. Do not add type hints to the function.
7. Explore `uv run pyrefly coverage check <file> --fail-under <min_coverage> --strict`. `--fail-under` lets you adjust the min coverage and `strict` considers types annotated as `Any` as if they were untyped. Play with the types of `count()` to see how the parameters work.
8. Explore `uv run pyrefly coverage report` to see a report of the type coverage within your file.

### Solution

VS Code setup:

- **Python › Analysis: Diagnostics Source** set to "Pylance + Pyrefly", so Pyrefly reports the diagnostics.
- **Python › Analysis: Pyrefly Version** left empty to use the latest release.

Results:

- **`average()`**, annotated with `list[int | float]`: calling it with strings raises a `TypeError` only at runtime, whereas `pyrefly check` reports the error before the code runs.
- **`maximum()`**: `pyrefly infer` adds nothing until the function is called, because it infers parameter types from call sites. After adding a call, the first run annotated the parameter as `list[int | float]` and a second run added the return type, which can only be inferred once the parameter type is known.
- **`minimum()`**, annotated with `Collection[int | float]`: with tuples and sets, it's the only call Pyrefly doesn't flag. Inferred types only reflect how a function was called, while a hand-written annotation can describe everything it accepts.
- **`count()`** and `pyrefly coverage check`: coverage is measured over *typable* slots, meaning each parameter and each return type. The file has 9: two per function, and one for `main()`, which has no parameters.
  - **No type hints:** 7 of 9 typed (77.78%). The check fails by default, since `--fail-under` defaults to 100%, and it also fails with `--fail-under 80`. With `--fail-under 75` it passes, but still warns that `count` is not fully typed.
  - **`numbers: Any`:** `Any` counts as typed, so coverage rises to 8 of 9 (88.89%) and `--fail-under 80` passes. The missing return type still triggers a `coverage-partial` warning.
  - **`--strict`:** `Any` counts as untyped, so coverage drops back to 7 of 9 (77.78%) and `--fail-under 80` fails again. `count` is now reported as `coverage-missing`.
- **`pyrefly coverage report`:** outputs a JSON report with a `symbol_reports` entry for each function, giving its `n_typable`, `n_typed`, `n_any` and `n_untyped` counts. For `count()` with `Any`, this shows `n_typed: 0, n_any: 1, n_untyped: 1`. The report keeps `Any` separate from real types, and it's what `--strict` uses to decide whether `Any` counts as typed.

## 012: Hello, Python 3.15 features!

This repo uses Python 3.15. It was created using `uv init --python 3.15`.

### Lazy import statements

The `lazy` keyword lets you keep your imports at the top of your Python file, but defers the work of importing it until you first use the module.

Create a program that imports `sys` normally but lazily imports the `json` module.

Then, write a line that inspects `sys.modules` and prints whether the `"json"` module is in there.

Then, use `json.dumps()` to create a JSON string from a dictionary of your choice. Inspect `sys.modules` again to see if the `"json"` module has been loaded.

#### Solution

To check if a module has been loaded you need to use its name as a string:

```python
"json" in sys.modules
```

Also, remember that `json.dumps()` takes a Python object and serializes it as a JSON string.

### Unpacking in comprehensions

Python 3.15 allows you to use `*` and `**` directly inside comprehensions, which is very useful when flattening lists of lists, or lists of dicts.

Given the list of daily temperatures: `[[18.2, 21.7], [17.9], [19.4, 23.1]]` and a list of config items: `[{"host": "db.local"}, {"port": 5432}]`:

1. Write some code that flattens those lists so that the result is: `[18.2, 21.7, 17.9, 19.4, 23.1]` and `{'host': 'db.local', 'port': 5432}`.

2. Repeat the exercises using `*` and `**` within the comprehensions to obtain the same results.

3. To illustrate that generator expressions support the starred form too, invoke `max()` and `sum()` with the list of daily temperatures without using an intermediate list. They should return 23.1 and 100.3 respectively.

4. To illustrate how to use it with dict comprehensions, consider the following dict:

    ```python
    layers = [
        {"host": "localhost", "port": 8000},
        {"port": 5432},
        {"debug": True},
    ]
    ```

    Write a snippet that transforms `layers` into: `{'host': 'localhost', 'port': 5432, 'debug': True}`

    Note that later key wins.

### New built-in types

`frozendict` has been introduced to freeze dictionaries (similar to what tuples do to lists, or frozensets do to sets).

1. Create a frozen dictionary of your choice (use `frozendict(dict)`). Try to edit the value of one of the keys, or add a key, and see what happens.

`sentinel` is a new type for missing values. It is typically helpful when `None` is a meaningful value in the given context.

1. Define a `sentinel` value `MISSING` (use `sentinel("MISSING")`).
2. Define a function `get_option(options, name, default=MISSING)` which gets the value associated to the given name or the default. If the default was not given and the value for the key wasn't found, a `KeyError` should be raised. Otherwise, the value should be returned.

For example, invoking the function with:

```python
get_option({"retries": None}, "retries") # -> None
get_option({}, "timeout", default=None)  # -> None
get_option({}, "timeout")                # -> KeyError
```

#### Solution

The `frozendict` part is trivial, but the sentinel values require a little elaboration.

The function implementation is as follows:

```python
MISSING = sentinel("MISSING")

def get_option(options, name, default=MISSING):
    option = options.get(name, default)
    if option is MISSING:
        msg = "No default given and option was not found"
        raise KeyError(msg)
    return option
```

We use `options.get()` as we would do in older versions of Python, but then, instead of checking if option is `None`, we check against `MISSING`. That let us distinguish between `None` (a potential valid value sent by the client) and the situation in which the client code didn't send any value:

```python
# option available, no default value provided
get_option({"num_retries": None}, "num_retries") # -> None 

# option not found, default value of None provided
get_option({"port": "8080"}, "num_retries", None) # -> None

# option not found, default value != None provided
get_option({"port": "8080"}, "num_retries", 3) # -> 3

# option not found, default value not provided
get_option({"port": "8080"}, "num_retries") # KeyError!
```


### Annotating type forms with `TypeForm`

Some functions take a type as an argument and return a value of that type.

Until now, such functions were annotated with `type[T]`. That only accepts actual classes, such as `int` or `list[int]`. Many valid *type expressions* are not classes, for example `None`, `Annotated[int, ...]`, `Callable[[int], str]`, a `type` alias, or a forward reference string like `"int"`. With `type[T]`, the type checker rejects them and can't work out what `T` is.

`TypeForm[T]` (PEP 747) accepts any valid type expression and infers `T` from it. It still rejects values that aren't type expressions, such as `42`.

Create a couple of functions:
- `parse_old[T](value: str, typ: type[T]) -> T`
- `parse_new[T](value: str, typ: TypeForm[T]) -> T`

Then wrap calls to both in `typing.reveal_type`, run `pyrefly check`, and compare the results. Pyrefly 1.4.1 reports:

| Argument | `parse_old` (`type[T]`) | `parse_new` (`TypeForm[T]`) |
|---|---|---|
| `int` | `int` | `int` |
| `list[int]` | `list[int]` | `list[int]` |
| `None` | error, `@_` | `None` |
| `Annotated[int, "meta"]` | error, `@_` | `int` |
| `Callable[[int], str]` | error, `@_` | `(int) -> str` |
| `Pair` (from `type Pair = tuple[int, int]`) | error, `@_` | `tuple[int, int]` |
| `"int"` | error, `@_` | `int` |
| `42` | error, `@_` | error, `@_` |

`@_` means Pyrefly couldn't solve `T`, so the caller gets no useful return type.

`TypeForm` can also annotate variables, and Pyrefly checks the assignment:

```python
optional_int: TypeForm[int | None] = int | None  # OK
wrong: TypeForm[int] = str  # error: type[str] is not assignable to TypeForm[int]
```

> **Note:** Pyrefly is lenient with `type[T]`. It accepts `int | None` and `Literal[...]` for it, even though stricter checkers such as mypy reject `int | None`. That's why those two aren't in the table.

### Closed `TypedDict` types and extra items

A `TypedDict` describes a dict with known keys, but until now it didn't say anything about keys it didn't list.

Now you can do the following:

```python
from typing import TypedDict

class Movie(TypedDict, closed=True):
    title: str
    year: int

class Headers(TypedDict, extra_items=str):
    content_type: str
```

Create these `TypedDict` classes and then:

- instantiate a `Movie` that includes the extra key `"rating"`.
- instantiate a `Headers` with `content_type` and an extra `"x-trace-id"` key with a string value.
- instantiate another `Headers` with `content_type` and an extra `"x-retries"` key with an int value.

Then print:

- `Movie.__closed__`
- `Headers.__extra_items__`

Then run the program and Pyrefly, and report what you get.

#### Solution

The first thing to notice is that those parameters are for the type checkers and not for the runtime. When you run the program you get 0 errors.

If you run `uv run pyrefly check` you'll get notified of those errors.

### The Python sampling profiler

The standard library now ships Tachyon in the new profiling package. It's a statistical profiler that samples the stack from outside the process.

You can run it using:

```zsh
uv run --python 3.15 \
  python -m profiling.sampling \
  run <program>.py
```

The report you get after executing it will tell you where most of the time is lost.

Create a program that performs the following:

1. Invokes a `greet_me()` function.
2. Invokes a function that loops over the first 1000 ints computing their sum.
3. Invokes a function that flattens a 3x3 matrix using starred unpacking.
4. Invokes a function that flattens the same 3x3 matrix using nested loops.
5. Invokes a function that prints a string with variable parts (received as parameters) using `+`.
6. Invokes a function that prints a string with variable parts (received as parameters) using an f-string.

#### Solution

Not implemented. The new profiler requires admin rights, which I don't have on my Mac.

### The new `math.integer` submodule

The `math` module has always focused on floating-point numbers, which made `math.factorial()` and other integer-related functions feel weird. Now it's easier to enforce integer arithmetic with that new `math.integer` submodule.

1. Import `math.integer`
2. Compute the integer square root of the number 2,000,000

### New floating-point helpers

The functions `fmax()` and `fmin()` now work properly with NaN, and `signbit()` distinguishes between `0.0` and `-0.0`.

Create a small snippet that compares the behaviors of `max` vs `fmax`, `min` vs. `fmin` (especially when passing NaN as first argument vs. passing it as a second argument) and the behavior of `signbit` when passed `0.0` and `-0.0`.

### Soft-deprecation of `re.match()`

The function `re.match()` matches at the start of the string, which is confusing. Now, a new function `re.prefixmatch()` is introduced instead to make it superclear where the matching starts. As a result, `re.match` is sort of soft-deprecated.

Use `re.prefixmatch()` to extract the year as a group from a date. Compare it with `re.match()` (should be the same).

### `array_hook` parameter in `json.loads()`

The new parameter `array_hook` lets you parse JSON arrays into something other than Python lists.

Test it by creating a snippet that loads the JSON array `[1, 2, 3]` and serializes it into a Python tuple. Compare it with the default behavior.

### `expand` parameter in `pprint`

The `pprint` module now accepts a new `expand` argument. When a container doesn't fit on one line, it prints one item per line, a trailing comma, and the closing bracket on its own line.

Print the following object with `expand=True` and compare it with the default behavior:

```python
config = {
    "name": "backup",
    "targets": ["/home", "/etc"],
    "schedule": {"hour": 3, "days": ["mon", "thu"]},
}
```

### `unicodedata.iter_graphemes()` to split text

When splitting text containing emojis, etc. the usual functions to split into characters don't work well. The new function `unicodedata.iter_graphemes()` helps with that.

Split the text `"Hello 🇪🇸!"` by perceived characters.

### `bytearray.take_bytes()`

The new method `bytearray.take_bytes()` removes the number of given bytes from the front of the buffer and returns it without making a copy.

Familiarize yourself with it using `bytearray(b"HTTP/1.1 200 OK\r\nRest of the request")`.

### The `^` operator in `collections.Counter`

The `^` operator in `collections.Counter` returns the symmetric difference between two counters.

Create a `Counter(nostra=3, frutti_di_mare=1)` and a `Counter(nostra=1, frutti_di_mare=1, ragazzi=2)` and compute the results of applying the symmetric difference to both.

Note that `frutti_di_mare` won't be reported in the results because its count is the same on both.

### ISO date shorthand

The `datetime.strptime()` method now understands the `%F` directive, a shorthand for ISO dates such as `2026-10-12`.

Parse today's date in ISO format using `%F` and print the resulting `datetime`.

### Structural pattern matching now supports positive sign

Define a function `classify(delta)` which uses structural pattern matching to report:

- up when it receives 1
- down when it receives -1
- flat when it receives 0

Within the function, use `+1`, `-1` and `0` in the cases of the pattern matching.

### New behavior for functions using `@contextmanager` in generators

In Python 3.14, using `@contextmanager` with generators was permitted but the context closed as soon as the generator object was created (even before the loop even started). Now it works correctly in Python 3.15.

1. Define a function `logged(label)` decorated with `@contextmanager` that prints:
    1. enter {label}
    2. yields
    3. exit {label}

2. Use `logged()` as a context manager inside a generator function `read_lines()` that yields `"first"` and then `"second"`.

3. Use a `for` loop that iterates over the results of `read_lines()`, printing them.

Run the program with Python 3.14 and 3.15 and compare the behavior.

HINT: use `uv run --python 3.14 python <program>.py`

### Looking to upgrade

If you're planning to upgrade and your project uses `uv` you can use the `--isolated` flag and `-W error::DeprecationWarning` to turn deprecation warnings into test errors.

That is, you can run:

```zsh
uv run --isolated --python 3.15 \
  pytest -W error::DeprecationWarning
```


## 013: Understanding sentinel values in Python

A sentinel value is a value that an algorithm treats as a signal rather than data. It marks a condition, such as "end of list" or "nothing was passed".

A sentinel is a marker that your code branches on, and it doesn't carry any information about the data you're processing.

For example, the value `-1` that you get when you're searching for a character on a string and it's not found:

```python
"Hello, world!".find("z") # -> -1: it's a marker, not data
```

One of the essential traits of the sentinel value is that it should stay distinct from every legitimate value your data can take, so that you can do:

![Sentinel processing loop](../99_diagrams/sentinel_processing_loop.png)

A common example of sentinels is using `None` for optional arguments, but it brings some limitations when `None` is a legitimate value that should be treated and processed as data.

Python 3.15 introduced a sentinel built-in type:

```python
sentinel(name: str, /, *, repr=None)
```

- `name`: required, positional-only, and must be a str.
- `repr`: optional, keyword-only, and defaults to `None`, which displays the sentinel name as the repr behavior.

By convention, you assign the sentinel to a variable whose name matches the string passed:

```python
MISSING = sentinel("MISSING")
print(MISSING) # -> MISSING
```

When the bare name might be unclear in context, you can use the `repr` argument:

```python
UNSET = sentinel("UNSET", repr="<unset>")
print(UNSET) # -> <unset>
```

A sentinel instance is truthy, hashable (you can use it as a dict key or set member), and equal only to itself.

Additionally, a sentinel assigned to a variable whose name matches the string passed at instantiation time is safe against `copy`, `deepcopy`, and `pickle` operations.

1. Define a sentinel instance `MISSING` and print its contents.
2. Define a sentinel instance `UNSET` with a custom `repr` `"<unset>"` and print its content.
3. Define a sentinel instance `STOP` and compare it with another sentinel and with itself. What operator would you use for comparing two sentinels?
4. Print the type of a sentinel and compare the types of two sentinels, using `type`. Check two sentinel instances against `sentinel` using `isinstance()`.
5. Suppose your Python app keeps its db settings in a TOML file:

    ```toml
    [db]
    host = "localhost"
    timeout = 30
    ```

    Now, your app defines a `get_setting(config, path, default)` that reads a dotted path like `"db.timeout"` and returns the corresponding value from the config.

    When the path doesn't exist, callers who don't pass a default value should get a `KeyError` exception, and callers who do pass one should get it back.

    Test the function with the following data and the toml config described above:

    ```python
    get_setting(config, "db.timeout") # -> 30
    get_setting(config, "db.port", default=5432) # -> 5432
    get_setting(config, "db.port") # -> KeyError: "db.port"
    ```

    HINT: you can get a dict out of a TOML file with the `tomllib` module using:

    ```python
    with open("settings.toml", mode="rb") as file:
        config = tomllib.load(file)
    ```

    Implement `get_setting` using a sentinel `NO_DEFAULT`. Check its behavior with the examples above. Also, use `inspect.signature` to print the signature of the function and confirm how clear it is.

    HINT: to type hint a sentinel, you use the sentinel instance, as in `str | int | NO_DEFAULT`.

6. Validate that a sentinel whose name matches the str you use to instantiate it is safe against `copy`, `deepcopy`, and `pickle` operations by working on the following example:

    You're building a staff directory for your company, where every employee maintains their own profile page. To keep edits small and avoid overwriting unchanged data, the edit form sends back only the fields the employee edited.

    A field that arrives as `None` means the employee deliberately cleared it, for example, to delete the `bio` field, the employee intends to prevent sharing their bio publicly. A field that is not sent means it wasn't changed. Therefore, `None` carries real meaning:
    - `None`: user cleared the existing value
    - not sent: user didn't edit the field

    Define a function `parse_patch(form)` that returns the dictionary with keys `name`, `bio`, `email` and the values found in the form.

    Then, define another function `apply_patch(profile, patch)` which returns the updated profile for the user after applying the patch. That is, `profile` represents the current contents of the user's profile in the db, and `patch` what the user has edited/cleared on-screen.

    The app should behave as follows:

    ```python
    profile = {
        "name": "J. Doe",
        "bio": "Data Scientist",
        "email": "jane@example.com",
    }

    patch = parse_patch({"name": "jane", "bio": None}) 
    # {
    #   "name": "jane",   # -> edited
    #   "bio": None,      # -> has been cleared
    #   "email": MISSING, # -> not sent
    # }

    apply_patch(profile, patch)
    # {
    #   "name": "jane",
    #   "bio": None,
    #   "email": "jane@example.com",   
    # }
    ```

    Then, use `deepcopy` to copy the result of invoking `parse_patch()` and validate that:

    ```python
    assert deepcopy(patch)["email"] is MISSING
    ```

    Similarly, using `pickle` confirm that:

    ```python
    assert pickle.loads(pickle.dumps(patch))["email"] is MISSING
    ```

7. Practice how you can use a sentinel to stop a loop without collisions by implementing the following scenario:

    You have a producer thread that hands you one word at a time for individual processing. You don't have control over the words that come in, so any string you pick as the stream terminator, or sentinel, can also arrive as real data.

    Suppose that it is agreed that the string `"done"` will be used as the sentinel. The producer sends the words one by one and then appends the sentinel to close the stream.

    Start by creating the producer as a generator function that sends the words `"ready"`, `"done"`, `"pending"` one at a time (HINT: use `yield`). Once the words have been sent, it sends the sentinel.

    Then, create the snippet that iterates over the producer's stream, printing the words received until the sentinel is received. Notice that the loop stops at the real word `"done"`, so `"pending"` is never processed.

    Finally, fix the collision by replacing the `"done"` string with a `DONE = sentinel("DONE")` marker.

## 014: Hello, t-strings

Python t-strings are a generalization of f-strings, designed to safely handle and process input values.

The main components of a t-string include static string parts and interpolations, which are accessible through the `Template` class.

You process t-strings by iterating over their components using attributes such as `strings`, `interpolations`, and `values` for safety and customized handling.

T-strings are especially useful for:

- Sanitizing SQL queries
- Escaping HTML code
- Generating dynamic logging messages

That's because t-strings let you intercept input values and act on them.

1. Refreshing f-string literals: define a variable `name`, a variable `day`, and a floating point variable `value`.

    Create the f-string that interpolates the values of those variables making sure that the value is printed with two-decimal digits.

2. Refreshing the `string.Template` class:

    The `Template` class in the `string` package offers safe templating mechanisms using the `$placeholder` syntax. It's ideal for cases where you want to avoid accidental code execution, such as with user-generated content.

    Create a `Template` instance that interpolates two string variables `name` and `day`. Then use the method `substitute()` and print the template.

3. Refreshing the `string.Formatter.parse()` method: This method is a lower-level tool that you can use to break down a format string into its components.

    Create a format string with a `city` field, formatted between quotes (HINT: use `!r`), and its `temperature` in Fahrenheit with two decimal digits.

    Then, iterate over the result of invoking `Formatter().parse()` on that string, which yields tuples of `literal_text`, `field_name`, `format_spec` and `conversion`, and analyze the results.

4. Hello, Python t-strings: 

    Create your first t-string that interpolates two string variables `name` and `day`. Print the t-string and analyze the results. Use the debug console to understand the internals of the t-string.

    Create a t-string that uses interpolation and is defined across multiple lines using `"""`.

5. Hello, `string.templatelib.Template` class:

    A t-string instantiates a `string.templatelib.Template` class that exposes the following attributes:
    - `interpolations`: holds a tuple of `Interpolation` objects, each representing the content of a specific replacement field.
    - `strings`: holds a tuple containing the static string components of a given t-string.
    - `values`: holds a tuple of input values.

    Create the t-string `"Hello, {input("Enter your name: ")} 👋 Welcome back!"` and inspect those elements in the corresponding `Template` instance.

    Create a variable `name` and `site` and a t-string that interpolates them (e.g., Hello name! Welcome to site!).

    Inspect `template.strings`, `template.interpolations`, and `template.values`.

    Print the following:
    - `t"{1}".strings`
    - `t"{1}{2}".strings`
    - `t"{1}{2}{3}".strings`

    Explore the results to understand that the number of static strings will always be equal to the number of interpolations plus one. In the examples above, you will see that the empty string represents the boundary between fields.

    Note that the attributes of a `Template` are read-only. If you try to modify them using their attributes (e.g., `strings`) you'll get an `AttributeError` exception.

6. Hello, `Interpolation` class: The `Interpolation` class represents the content of a concrete placeholder or replacement field.

    It exposes four key attributes:

    - `expression`: holds the input expression
    - `conversion`: defaults to `None` and can hold either the `s`, `r`, or `a` that corresponds to the `!s`, `!r`, or `!a` flags that manage different string representations.
    - `format_spec`: optionally holds a formatting string such as `"10.2f"` that you add at the end of the replacement field to specify the format you want to apply to the input value.
    - `value`: holds the value that results from evaluating the interpolation expression without applying any formatting conversion.

    All of these attributes are read-only.

    In Python, an expression is a combination of values, variables, operators, and function calls that you can evaluate to produce a concrete value or object.

    In t-strings, you can insert Python expressions into a given replacement field: from a simple variable to a complex expression that combines several operators and objects.

    When Python runs a t-string literal, it stores the source text of the expression you place in each replacement field in the `expression` attribute of the corresponding `Interpolation`.

    Create the variables `a` and `b` with values 4 and 2 (in one line). Then define the t-string `"Is a divisible by b? {expr}"`, where `expr` is the expression that checks whether a is divisible by b. Then examine the resulting expression by having a look at the `Template` object, and also using the `expression` attribute.

    The `value` holds the value resulting from the expression.

    Define two variables `width` and `height` and the t-string that computes the area of a rectangle of such width and height (e.g., The rectangle's area is xyz cm²). Use the `value` attribute to have a look at the result of the expression.

    The `conversion` attribute contains whether the t-string included "!r", "!s", or "!a" and in such cases stores `r`, `s`, or `a`:

    - `!r`: calls `repr()` for dev-level representation of the object
    - `!s`: calls `str()` for user-level representation of the object
    - `!a`: calls `ascii()`, which returns a printable representation of an object, escaping any non-ascii characters such as `é`.

    Create the t-strings `t"{42!r}"` and `t"{'café'!a}"` and inspect what `conversion` holds.

    The `format_spec` attribute holds the format specifier used in the corresponding interpolation.

    Create the t-string `"Balance: {balance}"` with `balance` being a floating-point number with 4 decimal digits. Then explore `format_spec` when you use a format specifier to show only two decimal digits, and when you don't.

7. Processing t-strings: Up until now, t-strings have just been fancy f-strings that happen to have additional attributes you can inspect. The real differences are the code you and the Python community will write to process t-strings.

    Template items: t-strings are iterables and iteration is the primary way to process them.

    Create a program that defines the variables: `name` and `site` and the template string "Hello, name! Welcome to site!", then iterate over the t-string printing the elements you get using `repr()` (HINT: use the corresponding conversion).

    Then modify your loop body so that it differentiates strings from interpolations.

8. An example of how to process t-strings.

    Create two variables `debit = 300.4344` and `credit = 450.5676`.
    Then calculate the balance in a variable and define a template string as:

    ```python
    "Credit: (credit, 2 dec digits), Debit: (debit, 2 dec digits), Balance: (balance: 2 dec digits)"
    ```

    Then, instead of simply using an f-string, use instead a t-string and create a function `build_report(template)` that:

    - checks if the argument received is a Template, and if not, raises a `TypeError`.
    - iterates over the elements of the template:
        - if it's a string, removes the trailing ", " and makes the string uppercase and adds it to the report
        - if it's an Interpolation, appends the value with the given format specifier but prefixes the amount with a $.
    - returns the report with certain trailing and header so that it looks like:

    ```
    Account Report:
    CREDIT:
    > $450.57
    DEBIT:
    > $300.43
    BALANCE:
    > $150.13
    ```

    Repeat the exercise but using structural pattern matching when iterating over the template elements.

    As a way to illustrate that you can also iterate over the values of a t-string, write a snippet that defines two variables `name` and `site` and a t-string that uses both, and then iterate over the template values printing them.

9. Other t-string features:

    - Demonstrate that you can concatenate multiple t-strings to build more complex t-strings by creating a t-string `first` and another `second` with two variables, then using the operator `+` to concatenate them. Inspect the resulting t-string.

    - Demonstrate whether you can concatenate a t-string and a regular string and that the result is a t-string.

    - Demonstrate that implicit concatenation works with t-strings by writing a t-string followed by space and another one. Also, use parentheses to write multiple t-strings across multiple lines.

    - Confirm that t-string support the self-documenting syntax `{x = }` by creating a t-string with two self-documenting interpolations for `x` and `y`.

    - Confirm that you can create raw t-strings by prefixing a t-string with `rt` or `tr`. Create a variable `path` holding `"C:\Users\Alice"` and a variable `regex` containing `"\d+"`. Then create a t-string containing both variables (as in Path: path, Pattern: regex).

    - Demonstrate that one t-string can be embedded into another one by creating a variable `value = 42` and a t-string that embeds another t-string.

10. T-strings lazy evaluation:

    T-strings are eagerly evaluated, but sometimes (e.g., when working on a logging framework) you might want lazy evaluation.

    Demonstrate that you can approach lazy evaluation by wrapping a template in a function:

    Write a function `lazy_greeting_template(name, day)` that takes two variables and returns a template that uses both. Demonstrate that the evaluation of input expressions is delayed until the function is called.

11. T-strings to string (hard):

    Write a function `to_string(template)` that takes in a template and returns the corresponding string.

    For example:

    ```python
    price = 234.8765
    to_string(t"The price is ${price:.2f}")
    # -> The price is $234.88

    header = "Report"
    to_string(t"{header:=^20}")
    # -> =======Report=======
    ```

    HINT: you will need to construct a normal string by iterating over the template components using functions such as `ascii()`, `repr()`, `str()` and `format(value, format_spec)`.

12. Sanitizing SQL queries.

    When working with SQL queries, interpolating input from untrusted sources can expose your code to SQL injection attacks.

    Consider the following example:

    ```python
    def select_student_info(username):
        return f"SELECT * FROM students WHERE name = '{username}'"

    select_student_info("jane") # OK
    select_student_info("'; DROP TABLE students;--") # SQL Injections!
    ```

    Write a function `sanitized_sql(template)` that prevents SQL injection by:

    - splitting the received SQL template into parts and params.
    - iterating over the elements of the template:
        - if it's a string, append it to parts (it's safe).
        - if it's an interpolation, append `"?"` to parts and append the corresponding value to params.
    - returning the query (as a `str`) and the params (as a `tuple`).

    Test it with:

    - `username = "'; DROP TABLE students;--"`
    - `template = t"SELECT * FROM students WHERE name = {username}"`

    Get `query` and `params` and print the sanitized query and the corresponding parameters.

13. Escaping HTML.

    Similarly to preventing SQL injection, you can use templates to properly escape HTML.

    Start by writing a function `generate_html(username)` that returns the piece of HTML `"<p>Hello, {username}</p>"`. Invoke it passing a real username and then a string such as `'<script>alert("Hi!")</script>'`, which demonstrates that the function is not safe.

    Then, create a safe version of the function `generate_safe_html(template)` which:

    - Checks if the argument received is a template or not. If it isn't, raise a `TypeError`.
    - Iterate over the elements of the template doing:
        - if it's a string: append it to the result (it was static)
        - if it's an interpolation, append the value after having escaped it using `html.escape()`.

    Check that it works for both arguments above.

14. Structured logging.

    While log messages are typically read by humans during early development or when checking errors, they are oftentimes parsed and analyzed by code or other tools. In order to do so, logs need to follow a common structured format. This is what's known as structured logging.

    Python t-strings introduce a powerful way to approach structured logging.

    - Initialize your standard Python logger using `logging.basicConfig` with level `INFO` and format "%(message)s".
    - Define the `TemplateMessage` class:
        - Create the initializer receiving a `Template` instance and save it as an instance variable.
        - Define a read-only attribute `message` as a `@property`. When invoked, you do the usual iteration: if it's a string you add it to the result, if it's an interpolation you add the result of invoking `str()` on the interpolation value.
        - Define a read-only attribute `values_dict` as a `@property`, in which you iterate over the `Template` creating a dictionary whose keys are the expressions of each interpolation and whose values are the interpolation values.
        - Define the `__str__` method that returns the user-level representation of the object as `"message >>> values_dict"`.
    - Test it with the following information:
        - Define the variables `action = "refund"`, `amount = 7`, `item = "keyboard"`.
        - Define a `TemplateMessage` instance with the contents "Process action: amount (with two dec digits) item".
    - Invoke the `logging.info()` method to see the result.

## 015: Hello, `asyncio` with t-strings

You can use `asyncio` with t-strings to perform async operations directly inside t-string placeholders, making it possible to generate formatted strings with dynamic, non-blocking operations.

Write a coroutine `greeting_template()` that returns a template whose placeholder awaits another coroutine `get_name()` that returns a string asynchronously after half a second (HINT: use `asyncio.sleep()`).

Then, in the main coroutine, await that `greeting_template()` coroutine and print the results.

## 021: Hello, function

Write a function that squares a number and print its result.

### Solution

The function was trivial, so I used the exercise to set up VSCode:

- Pyrefly as the only language server (Pylance disabled).
- Inlay hints for inferred types and argument names.
- Google-style docstrings.

## 022: Higher-order functions

Create a function `add(x, y)` that sums up the numbers received as arguments, and a function `sub(x, y)` that subtracts those numbers.

Define the function `compute(x, y, op)` that receives as arguments two numbers and a function such as `add()` or `sub()`, and use it to perform some calculations.

### Solution

Functions are first-class objects, so `add` and `sub` can be passed to `compute()` like any other value:

- `op` is annotated by hand as `Callable[[float, float], float]`.
- `Callable` is only needed for annotations, so it's imported with a `lazy` import (Python 3.15+).
- Added a VSCode ruler at column 79 to match Ruff's `line-length` setting.

## 023: Using functions from the `math` library

Write a program that imports the `math` library to:

- print the values of $\pi$ and $e$.
- compute the square root $\sqrt{144}$.
- compute $\sin(2\pi)$.

## 024: Using complex numbers

Python supports math operations with complex numbers. Define the complex numbers $3 + i$ and $100 + 10i$, with $i$ being the imaginary unit, and print their sum and product.

HINT: use `j` to represent the imaginary unit.

## 025: Generating random numbers

Using the `random` library from Python's standard library:

- produce a random integer between 0 and 10 (inclusive).
- produce a random floating-point number between 7.5 and 10.5 (HINT: use `uniform`).

## 026: special functions `bit_length()` and `id()`

Use the `bit_length()` to return the number of bits needed to represent an integer and a floating point number.

Use the `id()` function to get the memory location of those objects.

Redefine the variables used to refer the previous variables and check if the addressed have changed or not.

## 027: hello, lists and unpacking

Create a named collection `months`, containing the name of the months from January to June. Print in the screen the first and 4th month. Using negative indices, get the month before last, and the last month.

Unpack the individual month names in their corresponding variable names.

## 028: hello, list slicing

Create a list with the numbers 1 thru 10 (inclusive).

+ Obtain a sublist of elements from the 2nd to the 5th (inclusive) and print the obtained list. Print also the length of the list using the `len()` function.

+ Obtain the sublist of elements from the 2nd to the one before last. Print the list and its length.

+ Do the same with the sublist of elements from the 2nd to last.

+ Repeat with the sublist of elements from the first to the one before last.

## 029: more unpacking and indexing

Given the following list of strings `["jane", "john", "jill", "jack"]`. Using indexing,

+ Define a variable that gets jack (use both unpacking with placeholders and indexing).
+ Define a sublist that captures all the names but jack in a list using slicing

## 030: yet more unpacking

Given the following list `[("jane", 21), ("john", 32), ("jill", 45), ("jack", 23)]`. Define a variable that gets jack's name and his associated value in the tuple.

Use the statement `print(f"Hello to {jack!r} who turns {jack_value} today!")` to print the results.

Get the results using negative indexes, and then repeat the exercise using `*_` to ignore the first elements.

| NOTE: |
| :---- |
| `!r` is used to quote the contents of a variable, and it is known as a *conversion flag*. Behind the scenes, !r invokes `repr()`. |

## 031: more on using the star `*` expression when unpacking

Consider the following list that contains the scores of a gymnastics event for a player. The scores are sorted in ascending order: `[6.1, 6.5, 6.8, 7.1, 7.3, 7.6, 8.2, 8.9]`.

Calculate:
+ min score
+ max score
+ middles scores (all but the first and last)
+ average score

Use the star operator when possible.

## 032: accumulating items with `_` while unpacking

Given a task described by the tuple:

```python
task = (1001, "Laundry", "Wash Clothes", "completed")
```

Create a statement that unpacks the first element as `task_id` and the last one as `status`, using the `_` operator to discard the other elements.

## 033: concatenating lists

Create two lists with the numbers 1, 2, 3 and 4, 5, 6. Concatenate them in a new list and print the resulting list.

## 034: Indexing from the back of a list

Create a list with the numbers 1 thru 10 (inclusive). Use negative indices to obtain:

+ the last element from the list
+ the one before last element.
+ the sublist containing the elements from the second to the one before last (included).
+ the sublist containing the last element, the one before last, and the preceding one in that order (HINT: use the slicing syntax with the extra "step" parameter `-1`)

## 035: Creating and accessing list of lists

Create a list with three elements, those elements being themselves lists:
+ 1, 2, 3
+ 4, 5, 6
+ 7, 8, 9

Then print the following elements:
+ third element of the first list
+ first element of the second list
+ second element of the third list

## 036: Iterating over the elements of a list

Create a list with the name of the months from January thru June. Iterate over the elements of the list using `for` printing the results.

## 037: Appending items to a list programmatically

Define an empty list and use a `for` loop to populates that empty list programmatically with the numbers from 0 to 99 using append. Print the list as it is being created.

In the `for` loop using the expression `range(start, end)`.

## 038: Sorting a list of numbers

Use the `sorted()` function to sort a set of 10 random floating point numbers.

## 039: sorting with a custom function

Define a simple class `Person` with `name` and `age` properties. Create a list of several instances of `Person` and sort them by age using `sorted()`.

## 040: Reversing a list of elements with `reverse`/`reversed`

Create a list with the numbers 1 thru 5 (inclusive). Use `reverse` and `reversed` to reverse the list. What is the difference?

## 041: Concatenate the elements of a list into a string using `str.join()`

Use `str.join()` to convert a list of characters, strings and numbers into a single string using `join()`.

+ characters: a, b, c
+ strings: alpha, beta, gamma
+ numbers: 1, 2, 3, 4, 5

Hint 1: Consider using `"".join()`
Hint 2: To convert a list of numbers into a single string you will have to convert each of the numbers. Consider using `map()`.

## 042: Splitting a string to create a list of strings

Given the multiline string:

```
1001,Homework,5
1002,Laundry,3
1003,Grocery,4
```

Use `split` to create a list of lists with the individual items, so that the result is:

```python
[['1001', 'Homework', '5'], ['1002', 'Laundry', '3'], ... ]
```

## 043: split and rsplit

Use `split` and `rsplit` on the multiline string:

```
This is line 1
This is line 2
This is line 3
This is line 4
This is line 5
```

| NOTE: |
| :---- |
| `rsplit()` starts the splitting from the end of the string and works backwards to the front. |
| Both `split()` and `rsplit()` allows for a second parameter `maxsplit`. |

+ Use `split()` to obtain a list with each each line.
+ Use `split()` to obtain a list in which the first three elements are the first three lines, and the fourth element is the remaining string (`"This is line 4\nThis is line5"`)
+ Use `rsplit()` to obtain a list with each line.
+ Use `rsplit()` to obtain a list in which the first element is the first two lines (`"This is line 1\nThis is line 2"`), and the rest are the corresponding lines 3, 4, and 5.


to understand the difference between them.

## 044: Find a first match in a list or iterable

Given a list containing the names "Linda", "Tiffany", "Florina", and "Jovann", use the method `index()` to find the first name whose length is 7.

## 045: Using `in` to check if an item belongs to a list

Given the list `["one", 2, "a", False]`, check whether `"foo"` and `"a"` are items in the list.

## 046: lists are mutable

Illustrate with the following example that lists are mutable. Given the list `["one", 2, "a", False]`.

+ Check that you can modify the second element, making it 14.
+ Check that you can append an element to the list.
+ Check that you can remove the first element

## 047: adding elements to a list

Check the different methods that can be used to add elements to a list:

+ `append()`
+ `extend()`
+ `+=`
+ `+`
+ `insert`

Explain what each of the different methods do and identify the scenarios in which they will be useful.

Then write a program doing:
+ define an empty list named `items`.
+ add an element `"one"` using `append()`.
+ add an element `"two"` after the previous one using `append()`.
+ add the element `"three"` using `extend()`.
+ add the elements `"four"` and `"five"` in a single operation using `extend()`.
+ add the element `"six"` using `+=`
+ add the elements `"seven"` and `"eight"` and `"nine"` using `+=`.
+ create a list by combining `[1, 2, 3]` and `[4, 5, 6, 7, 8]`.
+ Insert the element `0` as the first element in the previous list.
+ Insert the element `3.5` between `3` and `4` within the list.


## 048: Removing items by value

Define a list with the contents `["one", "two", "three", "two"]`. Use `remove()` to remove the element `two`. Are both elements removed?

### Solution

No, only the first element is removed.

## 049: Copying a list using slicing

Using the slicing syntax to copy the contents of a list. Validate that the list has been copied.

## 050: sorting the elements of the list

+ Given the list `[1, 4, 2, 6, 3, 5]` sort it *inline* using the `sort()` method.
+ Given the list `["one", "two", 'a', False]`, try to sort it and see what happens.
+ Use `sorted()` to get the sorted list of `[1, 4, 2, 6, 3, 5]` without affecting the original list.

## 051: Custom sorting

Given the list of strings `["Eloy", "carlos", "Antonio", "ascen", "gloria"]`, sort it using the default comparer, and a custom one that dismisses whether the string is capitalized or not.

## 052: Creating and accessing tuples

Create the following:

+ `tuple_1`: the tuple containing the elements 1 and 2.
+ `tuple_2`: the tuple containing the elements a, b, c, d
+ `tuple_3`: the tuple containing the elements 1, 2, 3, 4, 5 without using parentheses.

The print:
+ the first and second element of `tuple_1`
+ the one before last, and last element of `tuple_2`
+ the tuple consisting of elements 2nd thru 4th of `tuple_3`.

## 053: Creating and accessing sets

Create a set statically of numbers with the numbers from 0 to 5.

## 054: Removing duplicates from a list with sets

Generate a list of 100 random numbers in the range 0-9 (inclusive).

+ Create the sublist of unique numbers.
+ Repeat the exercise but this time, report how many random numbers you need to obtain the numbers 0-9. Execute this process multiple times to get an average of how many randoms are needed.

## 055: Complement, Union, and Intersection operations on sets

Consider the set named *sample space*, denoted as $ S = \{ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 \}$.

And the events also represented by sets:
  + $ A = \{ 0, 2, 4, 6, 8 \}$,
  + $ B = \{ 1, 3, 5, 7, 9 \}$,
  + $ C = \{ 2, 3, 4, 5 \} $,
  + and $ D = \{ 1, 6, 7 \} $.


Use Python to calculate:

1. $ A \cup C $
2. $ A \cap B $
3. $ C' $
4. $ (C' \cap D) \cup B $
5. $ (S \cap C)' $
6. $ A \cap C \cap D' $

Use both the operation names and the overloaded operators (HINT: | -> union, & -> intersection, - -> complement).

## 056: Checking if a set is a superset of other

Given the sets:

```python
set1 = { "Idris", "Jason", "Kenneth"}
set2 = { "Jason" }
```

Check whether `set2` is a superset of `set1`.

HINT: use `issuperset` and the overloaded operator `>`.

## 057: Creating a dictionary with literals

Create a dictionary representing a dog with keys name and age and populate it with values.

Then access the individual values to print a message for the dog.

Try to access a non-existing key (e.g., breed) and see what happens. How can you prevent that error.

## 058: Using `get` and specifying default values

Create a dictionary representing a person with keys name and age. Illustrate how you can access the values using both the syntax `d["key"]` and `d.get("key")`. Explore the `get()`'s second parameter to specify a default value when accessing a non-existent property such as nationality.

## 059: Converting a dictionary into a list

Use `list` to convert a dictionary representing a person with keys name and age. Did you get the expected results?

Try again using the `items()` method on the dictionary. What did you get?

Try with the `keys()` and `values()` methods. What did you get?

Iterate through the dictionary printing:

```
key=<key>, value=<value>
```

## 060: Removing keys from a dictionary using `del`

Create a dictionary representing a person, with keys name and age and city. Use `del` to remove the age property, and print the dictionary.

Investigate the methods `pop()` and `popitem()`. Finally, use `clear()` to clear the dictionary.


## 061: Copying a dictionary

Create a dictionary with keys name of the country and value its corresponding capital.

Create a copy of the dictionary using the `copy()` method.

Then add a new capital to the copy and print both dictionaries. Check that the memory address is different.

## 062: Creating a dictionary with a dictionary generator

You can use the following syntax to create dictionaries dynamically:

```python
{key:value for elem in elems}
```

Use this syntax to create a frequency map for the characters found in a string.
For example, the string `jason isaacs` should produce:

```python
' ': 1, 'j': 1, 'a': 3, 's': 3, 'o': 1, 'n': 1, 'i': 1, 'c': 1
```

HINT: use count() not an if in the dict generator

## 063: creating a dictionary with two lists

In python, it's fairly common to work with two lists in parallel (e.g., in plotting libraries is common to use a list for x-axis values and another for the y-values). However, it might be useful to work with a dictionary in which the keys are one of the lists, and the value the other one.

Consider the following lists with ids and tasks:

```python
ids = [101, 102, 103]
tasks = ["Laundry", "Homework", "Soccer"]
```

Create a dictionary out of the two lists so that you end up with a dictionary like:

```python
desired_output = {101: "Laundry", 102: "Homework", 103: "Soccer"}
```

Hint: consider using the `zip()` function.

## 064: using `dict.fromkeys()`

The function `dict.fromkeys()` lets you create a dictionary whose keys are given in an iterable passed as an argument.

Use that function to create a dictionary whose keys are status, urgency, and content. What are the values given in the dictionary.

Explore the use of `dict.fromkeys()` second parameter to give the dictionary values a default value.

### Solution

The default values are `None`.

## 065: creating and iterating over ranges

Create a range object containing the numbers from 0 to 9, print it, and iterate over it printing only the even numbers.

## 066: Materializing ranges

Create a range of the odd numbers from 5 to 15. Materialize it and print the results.

## 067: Hello, list comprehensions

Create a list containing the first cubes from 0 to 9 using both an imperative approach (i.e., using a loop), and a declarative one using a list comprehension.

## 068: nested loops in list comprehensions

Using list comprehensions, create a list of all the months in 2020-2025, so that the resulting list looks like

```python
[
  "Jan, 2020"
  "Feb, 2020"
  "Mar, 2020"
  ...
  "Dec, 2020"
  "Jan, 2021"
  ...
  "Dec, 2025"

]
```

## 069: more nested list comprehensions

Using list comprehensions create a list of lists with all the months from 2020 to 2025, so that the months for a year are defined in their own *vector*.

That is, the resulting list should look like

```python
[
  ["Jan, 2020", "Feb, 2020", ... "Dec, 2020"],
  ["Jan, 2021", "Feb, 2021", ... "Dec, 2021"],
  ["Jan, 2022", "Feb, 2022", ... "Dec, 2022"],
]
```

## 070: combination of elements using list comprehensions and tuples

Create the combination of elements:

$$
(x, y)  \text{ where }  -1 <= x <= 5 \text{ and } 0 <= y <= 1
$$

## 071: list comprehensions and generators

Using a list comprehension, write a snippet that computes the sum of the squares of the first 1,000,000 integers. Calculate the memory used by the list comprehension using `__sizeof__()` dunder method on the list.

Repeat the exercise using a generator that *yields* the next square every time it is called. Apply `__sizeof__()` on the generator function and compare.

## 072: infinite generators

Create a generator function `count()` that yields the integer numbers starting from 0. Try to invoke the generator object it returns (e.g. `count()()`). What happens?

Then print the numbers from 0 to 10 in three different ways:
+ using `itertools.islice()`.
+ using a `for` loop with `break`.
+ calling `next()` repeatedly on the generator object.

## 073: generators and list comprehensions

Using [Exercise 072](#072-infinite-generators) as an inspiration, create a generator `count(start, end)` that produces the numbers from `start` to `end`. Then use a list comprehension to collect those values in a list.

## 074: generator comprehensions (aka generator expressions)

A generator comprehension is a special type of syntax for generators that lets you define generators in a much more compact way.

```python
# generator comprehension
(expr for elem in iterable)
```

Use the generator comprehension syntax and the regular syntaxt to create a generator that produces the squares from zero to 9.

Repeat the exercise to return the squares of the first million integers.

## 075: generator expressions within functions

Confirm that you don't need to use the parenthesis in a generator expression when you are creating the generator expression directly in the invocation of a function by creating a snippet that returns the sum of the firs million integers.

## 076: Fibonacci sequence using a generator

Write a snippet that returns the Fibonacci sequence using a generator.

## 077: hello, zip!

Use the `zip()` function to combine the list of numbers from 1 to 3 and the characters a, b, and c.

## 078: zipping iterables with different number of items

By default, `zip()` stops zipping when the iterable with the fewest number of items is exhausted.

Confirm this fact by zipping the range of numbers from 0 to 3 (that is, 0, 1, 2) and the list of letters a, b, c, d.

From Python 3.10, an optional parameter `strict` was added to the function. Check what happens when you try to zip iterables of different size when `strict=True` and when `strict=False`.

## 079: zip_longest()

Illustrate the use of `zip_longest` from `itertools` package to zip the iterables `range(3)` and `range(4)`. What is the result when compared to `zip()`.

## 080: old-school string formatting

Although this syntax is considered legacy, create a function `birthday(name, age)` and returns a formatted string that returns "Hello to {name} who turns {age} tomorrow" using the old school syntax:

```python
str_with_%_placeholders % (var1, var2, ..., varN)
```

## 081: more old-school formatting with `format()`

Another old-school way of format strings used `format()` function.

Create a program that uses `format()` to print the message `"My favorite vector is (2, 5)"` where the vector is a variable.

Create another snippet that returns "Hello to Adri who is turning 17 tomorrow, and his favorite number is 5", with "Adri", 17, and 5 being variables.

## 082: using f"..." (f-strings) templatized strings

Repeat the previous exercise [081](#081-more-old-school-formatting-with-format) using f-strings.

## 083: iterating over a bytes literal `b"..."`

Define the bytes literal `b"Hello ABC abc 123"`. Note that the `b` prefix makes it a `bytes` object, not a `str`. Print it, then loop over it. What type is each element you get?

For each element, print the character it represents and its value in hexadecimal, for example `'H' = 0x48`.

HINT: use `chr()` to turn a byte back into a character, and the `#x` format specifier to show it in hex.

## 084: applying format specifiers in f-strings

The syntax especification when interpolating in f-strings is as follows:

```python
f"Hello, {expr:[padding_char]{<,^,>}width}
```

where
+ `expr` is the interpolated expression.
+ `padding_char` is the character that will be used for padding (optional, default being space).
+ `<`, `^`, `>` sets the alignment to left, center, or right (respectively).
+ `width` is an integer that sets how long the string will expand (for alignment purposes)

As an exercise, given the following lists:

```python
task_ids = [1, 2, 3, 99999]
task_names = ["Do homework", "Laundry", "Pay bills", "012345678901"]
task_urgencies = [5, 3, 4, 999]
```

Use the correct format specifiers to achieve the following report:

```
task_id  task_name  task_urgency
   1     Homework         5
   2     Laundry          3
...
```

Create a function `print_formatted_records(fmt)` that can receive the format specifier and use use it to test different formats. As an example, what format should be used to get the following output?

```
*****Task ID**********Task Name**********Urgency******
********1************Do homework************5*********
********2**************Laundry**************3*********
********3*************Pay bills*************4*********
******99999**********012345678901**********999********
```

HINT: the trick is that you can use curly-braces within interpolations, as in `{'hello':{format_spec}}`.

## 085: Formatting numbers

Create program that that prints:
+ 1000000007 as a decimal number with thousand separators.
+ 1.23456 as a decimal number with 2 decimal digits
+ 1.23456 as a decimal number with 4 decimal digits
+ 0.00000000412733 using scientific notation
+ 0.00000000412733 using scientific notation with 2 decimal digits
+ 0.00000000412733 using "general notation"
+ 0.00000000412733 using "general notation" with 2 decimal digits
+ 0.179323 as a percentage
+ 0.179323 as a percentage with 2 decimal digits
+ 12 as a hex value with alpha chars in lowercase
+ 12 as a hex value with alpha chars in uppercase
+ 12 as a hex value prefixed by 0x
+ 12 as a binary value

## 086: Escaping curly braces in f-strings

Given a product described by the dictionary:

```python
{"name": "Vacuum", "price": 130.675}
```

Write the output:

```
Vacuum: {130.68}
```

## 087: using special specifiers `=` and `!r`

+ Define the variable `x = 57` and print it with the special identifier `=`
+ Define the variable `"hello"` and print it with the special identifier `=`
+ Define the variable `x = 57` and print it with the special identifier `!r`
+ Define the variable `"hello"` and print it with the special identifier `!r`
+ Define a function and print the result of invoking the function using the special identifier `=`

| NOTE: |
| :---- |
| `!r` is used to quote the contents of a variable, and it is known as a *conversion flag*. |

## 088: Invoking functions with named parameters

Create a function `birthday(name, age)` that returns a birthday greeting and invoke it passing `age` as the 1st parameter and `name` as the 2nd.

## 089: Hello, `**` operator

The `**` operator (as in `**kwargs`) is used to pass a *keyworded*, variable-length argument list to a function.
As with the `*` operator, it behaves differently in the function declaration than it does when invoking the function in the client code, but it follows the same pattern:
+ When defining a function signature, it identifies a parameter as a variable-length, key-value argument.
+ When invoking a function, it lets you pass a dictionary object to a function requiring explicit key-value arguments (or `**kwargs` type of argument).

Practice `**` on both sides of a call:
+ Create a function `birthday(name, age)` that returns a birthday greeting.
+ Create a function `print_birthday_greeting(**kwargs)` that collects its keyword arguments in `kwargs`, prints them, and then forwards them to `birthday()` with `**kwargs`.
+ Invoke `print_birthday_greeting()` by unpacking a dictionary with keys `name` and `age`.

## 090: Hello, default and optional arguments

Create a function `birthday_greet(name, age)` in which `age` is an optional parameter, and `name` has the default value of `stranger` and invoke it with different sets of arguments.

## 091: Default arguments and `**kwargs`

Reimplement 090's `birthday_greet()` as `birthday_greet(**kwargs)`, so it takes no named parameters and returns the greeting:
+ Read `name` and `age` from `kwargs` with `.get()`, using `"stranger"` as the default for `name`.
+ If `age` is missing, return `"Hello, <name>."`. Otherwise, return `"Hello, <name> who turns <age> today!"`.
+ Check it with asserts for every combination: no arguments, only `name`, only `age`, and both.

## 092: Lambdas, unnamed inline functions

The syntax to create lambda functions in Python is:

```python
lambda arg1, arg2, ..., argN: impl
```

Lambdas are only considered Pythonic when they are simple, one-off, one-liners. If you plane to reuse the function is much better to use the `def` keyword and name the function.

Create a lambda function that computes the result of adding three numbers. Use that lambda function as an argument to a `compute(n1, n2, n3, op)` function.

## 093: Immediately applying parameters to a lambda

Create a lambda function that returns the next integer to a one given. Invoke it in the same line of declaration.

## 094: Using lambdas as arguments

Consider the following list of named tuples:

```python
from typing import NamedTuple

class Task(NamedTuple):
  title: str
  description: str
  urgency: int


tasks = [
    Task("Homework", "Physics and math", 5),
    Task("Laundry", "Wash clothes", 3),
    Task("Museum", "Egypt exhibit", 4),
    Task("Toaster", "Clean the toaster", 2),
    Task("Camera", "Export photos", 4),
    Task("Floor", "Mop the floor", 3),
    Task("Internet", "Upgrade plan", 5),
    Task("Utility", "Pay bills", 5)
]
```

Use a lambda to get the list sorted by urgency, in reverse order.

## 095: Lambdas and Pythonic solutions

+ Consider the list of numbers: `[-4, 3, 7, 0, -6]`. Sort them using their absolute value. Can you find a more Pythonic way to implement the solution without using a custom lambda?

+ Consider the following list of tuples representing a student's scores in Math, Science, and Art. Find out what tuple has the highest score (i.e., what's the highest value found in all the values). Try to write the more succinct, more Pythonic solution.

```python
scores = [(93, 95, 94), (92, 95, 96), (94, 97, 91), (95, 97, 99)]
```

HINT: similar to `sort()` and `sorted()`, `max()` allows you to pass a custom function. Make use of it.

## 096: functions as objects

Functions are first-class citizens in Pythons. As such, they can be used as arguments to other functions, kept in data containers such as dicts, and lists, etc.

Define the following dummy functions that return a string identifying themselves: `get_mean(data)`, `get_min(data)`, `get_max(data)`.

Define a dictionary with keys: `mean`, `min`, `max` and with values being the functions recently defined.
Then define a function `process_data(data, action)` that applies the given action to the data.

## 097: map, filter, and reduce

The higher order functions `map` and `filter` are available in Python's core package, while `reduce` is available in `functools` standard library.

Familiarize yourself with those functions by creating three snippets that:
+ Use `map` to create a list of squares given a list of integers.
+ Use `filter` to filter out odd numbers from a given list of integers.
+ Use `reduce` to calculate the sum of a given list of numbers.

Do this functions materialize the results?

## 098: `map` as an iterable

The `map` function creates a map iterator which you can use to transform every element of an iterable.

Consider the list of strings `["1.23", "4.56", "7.89"]`. Create a program that transforms that list of strings into a list of floats.

## 099: Hello, closures

Using closures, implement a function `make_power_fn(power)` that returns a function `fn(base)` that ultimately produces the result `base ** power` when invoked.

Create another function `increment_maker(num)` that returns a function that increments its argument by num.

## 100: Weird function signatures

Python functions can have weird function signatures when using operators such as `/` and `*`. Those are typically used in library functions to expose a better DX to its consumers.

Consider the function with signature `def weird(param1, param2, *, prefix=None, **kwargs)`. Within the function, create the code to announce the values of the parameters received.

Try to do the following invocations, explaining the behavior (note: certain invocations might fail):
+ weird("p1", "p2")
+ weird(param2="p2", param1="p1")
+ weird("p1", "p2", "other")
+ weird("p1", "p2", some="some", other="other", values="params")
+ weird("p1", "p2", prefix="yay", some="some", other="other", values="params")

Then define the function `def normal(param1, param2, prefix=None, **kwargs)` and test the invocations that fail. What do you think is the purpose of `*`.

### Solution

A bare `*` makes every parameter after it **keyword-only**: it can't be passed by position. 

That's why `weird("p1", "p2", "other")` raises a `TypeError`, while `normal()` silently binds `"other"` to `prefix`. The purpose is to make callers name optional settings explicitly, so an extra positional argument can't end up in the wrong parameter by accident.

## 101: Basics of Classes

Create a class `Duck` with a method `quack()` that announces itself in the console. Create an instance and invoke the method.

## 102: Initializers

Create a class `Duck` with an initializer that takes a name and color attributes. Then create a `quack()` method that announces itself showing the values of those attributes. Check also how you can access the object instance values from outside the class.

## 103: Rectangle class

Create a `Rectangle` class with the following capabilities:

+ A `Rectangle` object can be instantiated by passing its width and height dimensions. (HINT: Python *constructors* are named `def __init__(self, param1, param2...)`, and they're called initializers).

+ A `Rectangle` must feature the following instance methods:
  + `scale`: which returns a new `Rectangle` with its dimensions scaled by the given factor
  + `area`: which returns the area of the rectangle
  + `__eq__`: which checks for equality
  + `__repr__`: which provides the string representation of a rectangle (used in `print`)

## 104: Operator overloading

Python supports operator overloading using special method names such as:
+ `__mul__`: when the class instance comes on the left-hand side
+ `__rmul`: when the class instance comes on the right-hand side

Enhance the `Rectangle` class from [Exercise 103](#103-rectangle-class) to support the following syntax:

+ `Rectangle(2, 3) * 2`, for scaling a rectangle, which requires implementing `__mul__`.
+ `2 * Rectangle(2, 3)`, for scaling a rectangle. which requires implementing `__rmul__`.

## 105: Class methods

Python support class/static methods through the `@classmethod` decorator. Also, these methods should be declared as:

```python
@classmethod
def method(cls, <param1>, ...):
    ...
```

Enhance the `Rectangle` class [Exercise 104](#104-operator-overloading) by defining a method `square(side)` which returns a rectangle whose dimensiones are the side x side.

## 106: The `__dict__` property

The `__dict__` property, when applied to a class instance returns the instance fields; when applied to a class returns the class methods.

Use this property on the `Rectangle` class from [Exercise 105](#105-class-methods) and in an instance of the class.

## 107: Square class using Inheritance

Python syntax for inheritance is:

```python
ClassName(superClassName):
  ...
```

Create a `Square` class that inherits from the `Rectangle` class used in [Exercise 106](#106-the-__dict__-property).

| HINT: |
| :---- |
| You will need to use `super().__init__(...)` to invoke the constructor of the superclass. |

## 108: Abstract classes

Python supports abstract classes by inheriting from a special class named `ABC`.

Create a simple class hierarchy following thse guidelines:
+ Create an abstract base class `Shape`. (HINT: you will need to `from abc import ABC`)

    + Create an empty implementation for the methods `area` and `scale`. This will set the interface. (HINT: to create empty implementations you can either use `pass` or `...`. Also, use the `@abstractmethod` decorator to tag the method as abstract)

    + Create an implementation of `__eq__` that relies on `__dict__` to check for equality, based on the underlying properties.

        | HINT: |
        | :---- |
        | `self.__dict__` is a regular `dict` holding the instance's fields, so you can index it (`self.__dict__["width"]`) or compare it with another `dict` using `==`. Return `NotImplemented` (not `False`) when `other` is not a `Shape`, so Python can try the other operand's `__eq__`. |

    + Create an implementation of `__mul__` and `__rmul__` that rely on `scale()`.

        | HINT: |
        | :---- |
        | Annotate `scale`, `__mul__` and `__rmul__` in `Shape` with `-> Self` (`from typing import Self`) rather than `-> Shape`. `Self` means "the class this is called on", so the type checker knows `2 * Rectangle(1, 2)` is a `Rectangle` (and has `width`), not just a `Shape`. In concrete classes, `scale()` can simply return its own class (`-> Rectangle`, `return Rectangle(...)`). Don't use `-> Self` there: returning a `Rectangle` would break that promise for a subclass like `Square`, which must override `scale()` anyway because its `__init__` takes different arguments. |

+ Create a concrete class `Rectangle` respecting the behavior implemented in the previous exercises.

+ Create a concrete class `Square` inheriting from `Rectangle` and respecting the behavior implemented in the previous exercises.

+ Create a concrete class `Circle`.

## 109: Class attributes

A *class attribute* is declared in the class body, outside of any method. It belongs to the class rather than to each instance, so every instance shares the same value. Read and update it through the class name (`MyClass.num_instances`).

Other languages, such as Java or C#, call these *static properties* or *static fields*. In Python, a *property* is something else: an attribute whose access goes through getter and setter methods, as you'll see in [Exercise 110](#110-getters-and-setters).

Create a class `MyClass` following these guidelines:
+ Give it an instance attribute `label`, set in `__init__`.

+ Add a class attribute `class_name` set to the name of the class.

    | HINT: |
    | :---- |
    | `MyClass.__name__` doesn't work here: the name `MyClass` only exists once the whole class body has run, so you get a `NameError`. Inside the class body, use `__qualname__`. Don't use the bare `__name__`: in the class body it holds the module's name (`"__main__"`), not the class's. |

+ Add a class attribute `num_instances` that starts at `0` and goes up by one every time an instance is created.

    | HINT: |
    | :---- |
    | Increment it through the class: `MyClass.num_instances += 1`. `self.num_instances += 1` reads the class value but then writes a new *instance* attribute that hides it, so the shared counter never changes. Reading through `self` is fine, and lets subclasses override the value (see [Exercise 122](#122-hello-function-type-hints)); only writes must go through the class. `MyClass.` gives one counter for the whole hierarchy; `type(self).` would give each subclass its own, starting from the parent's count. |

+ Implement `__repr__` using `__dict__`, as in [Exercise 106](#106-the-__dict__-property). Notice that `class_name` and `num_instances` don't show up: they live in `MyClass.__dict__`, not in the instance's.

+ Document both kinds of attributes in the class docstring's `Attributes:` section, starting each class attribute's description with "Class attribute."

+ In `main()`, create one instance and print `num_instances`, then create a few more in a loop and print a message such as `A total of 5 MyClass instances were created.`

## 110: Getters and Setters

There are two ways of creating setters and getters in Python.

+ using the `property()` function which identifies the functions that will act as setters, getters, and delete functions (note that you have to include a snippet of *static code* (not bound to any method) in the class definition):

    ```python
    def set_something(self, value):
      self.__something = value

    def get_something(self):
      return self.__something

    def del_something(self):
      del self.__something

    something = property(get_something, set_something, del_something)
    ```

+ using the `@property` decorator on the functions

    ```python
    @property
    def something(self):
      return self.__something

    @something.setter
    def something(self, value):
      self.__something = value

    @something.deleter
    def something(self):
      del self.__something
    ```

Create a simple `Person` class with name and age properties using the two approaches described above.

## 111: Creating read-only and write-only attributes

The properties from [Exercise 110](#110-getters-and-setters) make it easy to create managed attributes that can only be read or only be written. A property with a getter but no setter is *read-only*. A property with a setter but no getter is *write-only*. In both cases, the missing operation raises an `AttributeError`.

Create a class `Person` following these guidelines:
+ Give it a read-only `name` attribute, set only in the initializer and never empty.

    | HINT: |
    | :---- |
    | Define only the getter with `@property`. In `__init__`, validate the name and assign the backing field (`self._name`) directly, since `self.name = name` would fail without a setter. |

+ Give it a write-only `note` attribute: every assignment adds a new note to the person (`p.note = "Prefers email"`). Reading `p.note` makes no sense, because a person can have many notes.

    | HINT: |
    | :---- |
    | The decorator form can't express this: `@note.setter` needs an existing `note` property, and you only get one by decorating a getter with `@property`. Use the `property()` function and pass just the setter: `note = property(fset=_add_note)`. |

+ Give it a read-only `notes` attribute that returns all notes added so far, oldest first.

    | HINT: |
    | :---- |
    | Keep the notes in a private `list`, but return them as a `tuple`. Returning the list itself would let callers modify it directly (`p.notes.clear()`), bypassing `note`. |

+ In `main()`, add a few notes and print `name` and `notes`. Then show that assigning `name` and reading `note` both raise an `AttributeError`.

## 112: Private fields in Python classes

Python does not support private/public qualifiers for class methods and attributes.

However, it is customary to prefix internal implementation methods and attributes with `_`. That approach gives a visual indication to the reader that those methods and attributes should not be used from consumer code. Note that this does not prevent the client code to use them.

Python also supports prefixing your methods and attributes with a double underscore `__`. This approach forces a *name mangling*, so that it'll be much more difficult for the class consumer to use that method or attribute (yet, it will be possible).

As a result, it is conventional to:
+ Use `_prefix` for names used in internal implementation details, but that you **want** to keep available to subclasses and end-consumer code.

+ Use `__prefix` for names used in internal implementation details that you **don't want** to make available to any code outside of the current class.

Create a class that have both type of fields to illustrate the concepts above. Namely:
+ when using `_prefix` the attribute/method is available to subclasses and consumer code. It is commonly called *protected attribute*.
+ when using `__prefix` the attribute/method is not available to subclasses or consumer code. It is commonly called *private attribute*.

Create a class `Vehicle` with private property `num_wheels` and a *hidden* property `has_engine`. Then define a subclass `Car` and verify that you can access the private property, but not the hidden one.


## 113: Checking the type of a class instance with `isinstance()`

The built-in function `isinstance()` lets you check if a class is of a particular type.

Create a simple class hierarchy (e.g., Vehicle, Car) and instantiate an object of each type.

Use `isinstance` to check:
+ whether it returns `True` when checking the `Vehicle` instance against `Vehicle` class.
+ whether it returns `True` when checking the `Car` instance against `Car` class.
+ whether it returns `True` when checking the `Vehicle` instance against `Car` class.
+ whether it returns `True` when checking the `Car` instance against `Vehicle` class.

What can you derive from the results?

## 114: Using `isinstance()` with built-in types

You can also use `isinstance()` to check for the type of built-in types using:
+ `str` for strings
+ `int` for integers
+ `float` for floating-point numbers
+ `complex` for complex numbers
+ `bool` for booleans
+ `list` for lists
+ `tuple` for tuples
+ `range` for ranges
+ `dict` for dictionaries
+ `set` for sets



Use `isinstance` to check:
+ that a string variable is actually a string
+ that a tuple is actually a tuple
+ that a dictionary is actually a dictionary

## 115: Using `issubclass()` to check if a class is a subclass of another class

The function `issubclass()` lets you check if a class is of a particular type.

| NOTE: |
| :---- |
| `issubclass` requires classes not instances. |

Create a simple class hierarchy (e.g., Vehicle, Car) and validate the behavior of `issubclass`.

How would you use `issubclass` if you only have access to a particular instance and not the class? (HINT: look for extra properties on the instance)

## 116: Hello, user-defined module

In Python, every `.py` file is a *module*. You import your own modules with the same syntax you use for the standard library:

```python
from [<package>.]<module> import <name>
```

Create a module `my_lib.py` in the same directory as the exercises program. In it, define a function `greet_me()` that prints a message, and a function `square()` that returns the square of the number it receives. Then import both functions in the main program of the exercise and call them.

## 117: Importing modules from a package

A folder of modules is a *package*. You import its modules with a dotted path:

```python
from <package>.<module> import <name>
```

Create a `utils/` folder with a module `my_lib.py` that defines a function `cube(num)`. In the main program, import and call `cube()`. Also import `square()` from the `my_lib.py` you created in [Exercise 116](#116-hello-user-defined-module). Both modules are named `my_lib`, but `my_lib` and `utils.my_lib` don't clash: the package keeps them apart.

| HINT: |
| :---- |
| Add an empty `__init__.py` to `utils/` to make it a *regular package*. Without it, the import still works: since Python 3.3, `utils/` becomes a *namespace package* (PEP 420). Namespace packages are meant for packages split across several directories, though, and ruff flags the missing file (`INP001`). |

## 118: The concept of `"main"` in modules

A module can be imported by other programs and also run as a standalone script. When Python runs a file directly, it sets that module's `__name__` to `"__main__"`. When the file is imported, `__name__` is the module's name instead. You can use this to guard code that should only run as a script:

```python
if __name__ == "__main__":
    ...  # code that runs only when executed as a script
```

Create a module `utils/db_module.py` with two functions, `delete_db()` and `create_db()`, that announce themselves using `print()`. Add a `__main__` guard that calls both. Running `python utils/db_module.py` should execute the guarded block. Importing the module from another program should not.

Then remove the guard and confirm that importing the module now calls both functions as a side effect.

## 119: Hello, informal docstring

A *docstring* is a string literal written as the first statement of a module, class, or function. Python stores it in `__doc__`, and `help()` and IDEs display it. PEP 257 describes the conventions:

```python
"""Summary line: what the thingy does, in one line.

Details spread across multiple lines: how to use it, recommendations,
examples, limitations, etc.
"""
```

- Use triple double quotes, even for one-line docstrings.
- Write the summary line in the imperative mood, as a command, and end it with a period: `"""Return the user's age."""`, not `"""Returns the user's age."""` or `"""This function returns..."""`.
- Describe what the function does and returns, not what it is (`"""Dummy function that..."""`) or how it does it. Implementation details change, and callers don't need them.
- Separate the summary from the details with a blank line.
- Don't repeat what the signature already says, such as the function's name or its parameter types.
- Docstrings are for the people who call the code. Comments (`#`) are for the people who maintain it, and explain *why* the code does something.

Create a program with a function `greet_me()` that prints a message announcing that it has been called, and document it following these conventions. In `main()`, call the function, then hover over the call to see how your IDE displays the docstring. Also try `help(greet_me)`.

| HINT: |
| :---- |
| Ruff's `google` convention turns off `D401`, the rule that checks the imperative mood. Add `extend-select = ["D401"]` under `[tool.ruff.lint]` to enable it. |

## 120: Hello, function docstring with parameters

Google-style docstrings document parameters, return values and exceptions in sections:

```python
def greet(name: str, *, shout: bool = False) -> str:
    """Return a greeting for the given person.

    Args:
        name: The person to greet.
        shout: If True, return the greeting in upper case.

    Returns:
        The greeting, ending with an exclamation mark.

    Raises:
        ValueError: If name is empty.
    """
```

Indent each section's entries by 4 spaces. With type hints, leave the types out of the docstring: the signature already shows them, and the default value shows that a parameter is optional. Write types in the docstring only for code without annotations, as in `name (str): The person to greet.`

Create a program with a function `quotient(dividend, divisor, taking_int=False) -> float` that returns `dividend / divisor`, or `dividend // divisor` (floor division) when `taking_int` is true. Add type hints and document it with a Google-style docstring.

| HINT: |
| :---- |
| Ruff's `FBT001` flags boolean positional parameters, because a call like `quotient(7, 2, True)` doesn't say what `True` means. Put `*` before `taking_int` to make it keyword-only: `quotient(7, 2, taking_int=True)`. |

## 121: Hello, alt docstring for functions

reStructuredText (reST) docstrings, the style used by Sphinx, document the same information with field lists:

```python
def greet(name: str, *, shout: bool = False) -> str:
    """Return a greeting for the given person.

    :param name: The person to greet.
    :param shout: If True, return the greeting in upper case.
    :returns: The greeting, ending with an exclamation mark.
    :raises ValueError: If name is empty.
    """
```

Each field name sits between colons, as in `:param name:`. Keep the fields together: a blank line starts a new field list. To continue a description on the next line, indent it. As in Google style, leave the types out when the code has type hints. For code without annotations, add `:type name: str` and `:rtype: str` fields.

Create a program with the same `quotient(dividend, divisor, *, taking_int=False) -> float` function as in exercise 120, but document it with a reST docstring.

| HINT: |
| :---- |
| This project's Ruff config sets `convention = "google"`. Ruff still checks the summary line, but it doesn't check reST fields, so it won't flag a malformed field or a missing `:param:`. |

## 122: Hello, function type hints

Type hints are annotations that specify the expected type of a variable, a class attribute, or a function parameter or return value. Strictly, the *annotation* is the syntax (`: str`, `-> str`) and a *type hint* is an annotation that gives a type, but in practice the two terms are used interchangeably.

Python doesn't enforce type hints at runtime. A separate type checker verifies them: these exercises use Pyrefly, as set up in [Exercise 011](#011-hello-pyrefly).

Create a class `Greeter` with:
+ A class attribute `_default_message` set to `"Hello, world!"`. Annotate it as `ClassVar[str]` (from `typing`), so the type checker flags any attempt to set it through an instance.
+ A method `say_hello(name=None)` that returns `"Hello, <name>!"`, or the default message when no name is given. Annotate its parameter and return value.

| HINT: |
| :---- |
| Annotate a parameter that may be `None` as `str \| None`. The older `Optional[str]` means the same thing. |

## 123: Annotating complex types

Complex types might require importing the `typing` package. In most modern Python, instead of `typing` you might import `collections.abc`.

Create a function `my_fun()` that takes a list of `float` and returns a function that takes an int and a boolean and returns a string.

HINT: you must use `Callable` to model arguments that are functions. The syntax is:

```python
from collections.abc import Callable

Callable[[arg1_type, arg2_type, ... , argN_type], ret_type]
```

## 124: Type aliases

A *type alias* gives a new name to an existing type, which makes long annotations shorter and easier to read. Since Python 3.12, define one with the `type` statement:

```python
type Coordinates = tuple[float, float]


def distance(a: Coordinates, b: Coordinates) -> float: ...
```

An alias doesn't create a new type. Wherever a `Coordinates` is expected, any `tuple[float, float]` works, and at runtime the values are plain tuples. To make a distinct type that the type checker keeps apart, use `typing.NewType`.

Create a type alias `NestedList` for a list of lists of strings. Then annotate a variable `my_super_list` with it, and print the variable's runtime type.

| HINT: |
| :---- |
| Older code defines aliases with a plain assignment (`NestedList = list[list[str]]`) or as `NestedList: TypeAlias = ...`. The `type` statement makes the intent explicit and is evaluated lazily, so an alias can refer to itself: `type Nested = list[str \| Nested]`. |

## 125: Annotating dicts

A dict annotation takes two type parameters, `dict[KeyType, ValueType]`: one for the keys, one for the values.

Create a dictionary with string keys and float values, and annotate it using type hints.

| HINT: |
| :---- |
| For a parameter your function only reads, prefer `collections.abc.Mapping[K, V]`: it accepts any mapping, not just `dict`, and tells the reader the function won't modify it. |

## 126: Annotating unions

A union says a value can have one of several types. Write it with `|`: `int | str` accepts an `int` or a `str`. A common case is `X | None`, for a value that may be missing, such as a parameter that defaults to `None`.

Create a function `load_model()` that takes a `model_name` string and an optional `cache_folder`, which can be a string, a `Path` or `None`, and returns nothing.

| HINT: |
| :---- |
| Older code writes `int \| str` as `Union[int, str]` and `X \| None` as `Optional[X]`, both from `typing`. They still work and aren't deprecated, but `\|` (Python 3.10+) is the preferred style, and Ruff flags the old forms (rules UP007 and UP045). |

## 127: Using `Any`

`typing.Any` marks a value the type checker doesn't check: anything can be assigned to it, and it can be used as anything. Use it when no precise type fits, such as the result of `json.loads()`.

Create a function `foo()` that returns a value of any type, for example one picked at random from a list of mixed values.

| HINT: |
| :---- |
| `Any` turns type checking off for that value, so use it sparingly. Ruff flags it in signatures (rule ANN401). If a function accepts anything but only handles it generically (printing or storing it), annotate it with `object` instead: the checker then stops you from calling methods the value may not have. |

## 128: Annotating optional values

`X | None` means a value is either an `X` or `None` (older code writes it `Optional[X]`, see 126). It's often paired with a `None` default, but the type and the default are separate: `x: int | None` with no default is still a required argument.

Create a function `foo()` with a keyword-only argument `flag` that can be `True`, `False` or `None`, defaults to `None`, and returns nothing.

| HINT: |
| :---- |
| Ruff flags boolean positional arguments (rule FBT001), because `foo(True)` doesn't say what `True` means. Making `flag` keyword-only (after `*`) forces `foo(flag=True)`. To tell `None` apart from `False`, test `flag is None`, not `not flag`. |

## 129: Annotating sequences

`Sequence[X]`, from `collections.abc`, accepts any ordered collection you can index and take the `len()` of, such as a list, tuple, string or range. It's read-only: it has no `append()` or item assignment. Annotating a parameter with `Sequence` instead of `list` accepts more argument types and tells callers the function won't modify the argument.

Create a function `print_sequence_elems(sequence)` that takes a sequence and prints each element with its index.

Can you pass it a `set` or a `dict`?

| HINT: |
| :---- |
| Import it from `collections.abc`, not `typing`: `typing.Sequence` is a deprecated alias, and Ruff flags it (rule UP035). A `str` is a `Sequence[str]`, so a `Sequence[str]` parameter also accepts `"abc"`. |

### Solution

No. You can't index a set or a dict by position (`d[0]` looks up the key `0`), so they aren't sequences, and the type checker rejects both. To accept anything you can loop over, annotate with `Iterable[X]` instead.

## 130: Annotating tuples

Tuples are annotated in two ways, depending on how they're used:

- **Fixed length, one type per position:** `tuple[int, str]` is exactly two items, an `int` then a `str`. This is the usual case, a small record such as a point or a row.
- **Any length, all the same type:** `tuple[int, ...]` is zero or more `int`s. The `...` is the literal `Ellipsis` object, not a placeholder in the docs: it means "repeat the previous type any number of times". It's only allowed as the second and last argument, so `tuple[int, str, ...]` is an error.

Lists don't need this distinction: `list[int]` already means any number of `int`s.

Create a 4-tuple holding an `int`, an `int`, a `float` and a `str`, and two tuples of different lengths that both have the type "any number of `int`s".

| HINT: |
| :---- |
| `tuple[int]` is a tuple of exactly one `int`, not of many: `(1, 2)` doesn't match it. The empty tuple's type is `tuple[()]`. If a fixed-length tuple's positions have meanings, a `NamedTuple` or a dataclass gives them names. |

## 131: building paths with `pathlib`

The `/` is overloaded in pathlib to allow you build paths in a succinct and intuitive way.

Create the file path `/path/to/file.ext` using this operator by creating a path `/path` and then adding the other components.

## 132: Copying and renaming files

Write a program that copies every file in a source directory whose name matches a wildcard into an output directory, renaming each copy to:

```
{prefix}_{counter}{extension}
```

`counter` starts at 1 and is zero-padded to three digits, and `extension` is the original file's suffix, such as `.jpg`.

Use `data/in/132_copying_and_renaming_files/` as the source and `data/out/132_copying_and_renaming_files/` as the output. With `prefix = "photo"` and `wildcard = "IMG*.jpg"`:

| Source file                 | Copied to       |
| :-------------------------- | :-------------- |
| `IMG_1642.jpg`              | `photo_001.jpg` |
| `IMG_1763.jpg`              | `photo_002.jpg` |
| `IMG_4598.jpg`              | `photo_003.jpg` |
| `diagram.png`, `README.md`  | not copied      |

| HINT: |
| :---- |
| `Path.glob(wildcard)` yields the paths in a directory that match a wildcard. `Path.suffix` is the extension, dot included. `src.copy(dst, preserve_metadata=True)` (Python 3.14+) or `shutil.copy2(src, dst)` copies a file. `f"{n:03}"` zero-pads a number to three digits. |

### Solution

- **`glob()` order is arbitrary.** It follows the file system's order, not the alphabet, so wrap it in `sorted()` to get the numbering in the table above. `enumerate(..., start=1)` gives the counter, already starting at 1: adding 1 to it as well numbers the copies from `002`.
- **Build paths from the script's folder, not the current directory.** `Path("data")` is relative to wherever you run the program from. Run it from another folder and `glob()` on the missing directory yields nothing, so the program "succeeds" without copying anything. `Path(__file__).parent / "data"` always points next to the script.
- **Nothing creates the output directory for you.** The first copy into a missing folder fails with `FileNotFoundError`. Git doesn't track empty folders, so either commit a `.gitignore` inside it (`*` then `!.gitignore`), as this repo does, or call `destination.mkdir(parents=True, exist_ok=True)` before copying. The `mkdir()` keeps working if the folder is deleted or the destination changes.
- **`copy()` vs `copy2()`:** both copy the contents and the permission bits; `copy2()` also keeps the metadata, such as the modification time, like `cp -p`. Prefer `copy2()` for backups or photos, where the original date matters, and `copy()` when the copy should look like a new file. Since Python 3.14, `src.copy(dst, preserve_metadata=True)` does the same as `copy2()` without importing `shutil`.

## 133: Using `with` to close files

Opening a file, writing to it and closing it looks like three safe steps, but if the write raises an exception, the close never runs. Write three functions that each write a string to a file in `data/out/133_ctxmgr_file_exceptions/`:

1. With no exception handling. Explain why this approach is weak.
2. With `try`/`finally`, so the file is closed even when the write fails.
3. With a `with` statement. Compare its safety and readability with the other two.

| HINT: |
| :---- |
| The file object that `Path.open()` returns is also a context manager: `with path.open("w") as f:` closes `f` when the block ends, whether it ends normally or with an exception. |

### Solution

- **Open the file before the `try`, not inside it.** If `open()` raises inside the `try`, `f` never gets a value, and `f.close()` in `finally` raises `UnboundLocalError: cannot access local variable 'f'`, which hides the real error. Only the code that runs once the file is open belongs in the `try`.
- **Why the first version is weak:** if `write()` raises, `close()` never runs and the file stays open until it's garbage-collected. CPython happens to do that soon, but it's an implementation detail, and `python -X dev` shows the `ResourceWarning` it emits.
- **What `with` does:** it's a `try`/`finally` you can't get wrong. The `open()` runs before the block starts, so the file is only closed if it was opened, and the close is never forgotten. Exercise 134 shows how a class supports `with`.

## 134: Supporting `with` in your own classes

Write a class `MessageWriter` that opens a file in `data/out/tmp/` and supports this syntax:

```python
with MessageWriter("messages.txt") as xfile:
    xfile.write("Hello, world!")
```

The file must be closed when the block ends, even if the block raises an exception.

| HINT: |
| :---- |
| `with` calls the object's `__enter__()` at the start of the block and binds what it returns to the `as` name. At the end of the block, even after an exception, it calls `__exit__(exc_type, exc_value, traceback)`. |

### Solution

- **`__exit__` signature:** all three arguments are `None` when the block ends normally:

  ```python
  def __exit__(
      self,
      exc_type: type[BaseException] | None,
      exc_value: BaseException | None,
      traceback: TracebackType | None,
  ) -> None:
  ```

  Returning `True` swallows the exception, so annotate `-> None` when `__exit__` never does. With `-> bool`, type checkers assume the code after the `with` may run even when the block raises.
- **Open the file in `__enter__`, not `__init__`:** `__exit__` only runs if `__enter__` succeeded, so a file opened in `__init__` would leak if anything failed before the `with` started.
- **Annotations:** `__enter__` returns `typing.TextIO`, a text file of any kind. A function that only writes can accept `io.Writer[str]` (Python 3.14+), which anything with a `write()` method satisfies.
- **`contextlib.contextmanager`** builds the same thing from a generator: the code before `yield` is `__enter__`, and a `finally:` after it is `__exit__`.

## 135: Exiting a program with `sys.exit()`

Write a program that rolls a die until it gets an odd number, and counts how many even numbers came up in a row before it. When the odd number appears, print the count and end the program with `sys.exit()`:

```
$ python 135_os_sys_exit.py
num_consecutive_even_rolls = 2
```

| HINT: |
| :---- |
| `random.randint(1, 6)` returns a number from 1 to 6, both included. Prefer `sys.exit()` to `quit()`: `quit()` is meant for the interactive shell, isn't available everywhere (`python -S` removes it), and doesn't work well in notebook cells. |

### Solution

- **`sys.exit()` raises `SystemExit`.** `finally` and `with` blocks still run on the way out. `SystemExit` derives from `BaseException`, not `Exception`, so an `except Exception:` doesn't stop the exit.
- **Exit status:** no argument or `0` means success, and any other number means failure. `sys.exit("message")` prints the message to stderr and exits with `1`. The shell shows the status with `echo $?`.
- **In larger programs,** functions return values and only the top level exits, usually as `sys.exit(main())` with `main()` returning the status. A `sys.exit()` deep in the code stops callers and tests from using the result.

## 136: Exiting a program by raising `SystemExit`

`sys.exit()` works by raising a `SystemExit` exception, so you can also raise it yourself, without importing `sys`.

Rewrite exercise 135 so that, when the die shows an odd number, the program prints the count and ends with `raise SystemExit`. A normal end should report success to the shell:

```
$ python 136_os_systemexit_exc.py
num_consecutive_even_rolls = 2
$ echo $?
0
```

### Solution

- **The argument is the exit status.** `raise SystemExit` and `SystemExit(0)` mean success. A string, as in `SystemExit("message")`, is printed to stderr and the status becomes `1`, a failure. Shells, scripts and CI read that status, so pass a message only when the program fails, and print normal output yourself.
- **`raise SystemExit(x)` and `sys.exit(x)` are the same thing.** `sys.exit()` only raises the exception for you. Use whichever reads better; `sys.exit()` is the more common.


## 137: `date`, `time` and `datetime` basics

The `datetime` module has three main types: `date` (a day), `time` (a time of day) and `datetime` (both). Arithmetic only works between values of the same type, but converting between them is easy.

Create a variable for each of these, and print it:

1. Today's date.
2. The current time.
3. The first day of 2027.
4. Noon.
5. The current date and time.
6. The datetime `1974-02-05T14:05:48`.
7. Subtract noon from today's date. Which exception do you get?
8. Convert a date to a datetime using the `datetime()` constructor.
9. Combine a date and a time using `datetime.combine()`.

| HINT: |
| :---- |
| `date.today()` and `datetime.now()` give the current values. Arguments you leave out of `time()` default to `0`, so `time(12)` is noon. Ruff's `DTZ` rules ask for timezone-aware values: pass `tz=` or `tzinfo=`, or call `.astimezone()` to use the local zone. |

### Solution

- **"Today" depends on the timezone.** A `date` has no timezone, so `datetime.now(tz=UTC).date()` is today *in UTC*: in Madrid at 00:30 on 20 December, that's still the 19th. For the local date or time, `datetime.now().astimezone()` gives an aware datetime in the local zone, and `.date()` or `.time()` takes the part you need.
- **Naive and aware datetimes don't mix.** `datetime.combine(today, noon)` is naive unless you pass `tzinfo=`. Comparing it with, or subtracting it from, an aware datetime raises `TypeError: can't subtract offset-naive and offset-aware datetimes`.
- **Catch the exception you expect.** Subtracting a `time` from a `date` raises a `TypeError`. Catch that, not `Exception`, so the `# noqa: BLE001` isn't needed.

## 138: Parsing a string into a timezone-aware datetime

`datetime.strptime(text, format)` parses a string into a `datetime`, using format codes such as `%Y` and `%d` to describe the layout. Neither string below says which timezone it's in, so the result is naive: treat both as UTC times and attach that timezone explicitly.

| String                | Parsed, as `str(dt)`        |
| :-------------------- | :-------------------------- |
| `1974-02-05T14:05:18` | `1974-02-05 14:05:18+00:00` |
| `17/05/2008 23:15:47` | `2008-05-17 23:15:47+00:00` |

| HINT: |
| :---- |
| See the [format codes](https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes) for `strptime`. `dt.replace(tzinfo=UTC)` attaches a timezone to a naive datetime without changing the clock time. |

### Solution

- **`.astimezone()` on a naive datetime assumes the machine's local timezone.** The result depends on where the program runs: `14:05:18+01:00` on a computer in Madrid, `+00:00` on a server set to UTC. It also stores a fixed offset, not a zone, so adding days across a daylight-saving change keeps the old offset. When the text doesn't say which timezone it's in, choose one in code with `.replace(tzinfo=...)`. Exercise 139 shows how to build timezone objects.
- **ISO 8601 strings don't need a format:** `datetime.fromisoformat("1974-02-05T14:05:18")` parses them directly, and it also reads an offset like `+01:00` if there is one. Use `strptime()` for other layouts.

## 139: Building timezone-aware datetimes

A `datetime` is *naive* when it has no timezone, and *aware* when its `tzinfo` says how far it is from UTC. The simplest `tzinfo` is a `datetime.timezone`, a fixed offset from UTC.

1. Create a `timezone` for your UTC offset, and use it as the `tzinfo` of a `datetime`.
2. Do the same with a named `timezone`, and read the name back with `dt.tzname()`.
3. Use `zoneinfo.ZoneInfo` for your region, such as `"Europe/Madrid"`, with one winter date and one summer date. Compare their offsets and names.

```
2026-12-20 10:01:37+01:00   tzname() = 'UTC+01:00'
2026-12-20 10:01:37+01:00   tzname() = 'CET'
2026-01-20 10:00:00+01:00   tzname() = 'CET'
2026-07-20 10:00:00+02:00   tzname() = 'CEST'
```

| HINT: |
| :---- |
| `timezone(offset, name)` takes the offset as a `timedelta`, such as `timedelta(hours=1)`, and an optional name. Pass the result as `tzinfo=` when you build the `datetime`. `dt.utcoffset()` returns the offset that applies on that date. |

### Solution

- **A `timezone` is a fixed offset, not a place.** The name is only a label: `timezone(timedelta(hours=1), "CET")` stays at `+01:00` all year, so a July date gets `+01:00` although Central Europe is on summer time (`+02:00`, CEST) then. `ZoneInfo("Europe/Madrid")` is a place: it knows the daylight-saving rules and picks the offset for each date. Use `ZoneInfo` for places, and fixed offsets for UTC (`datetime.UTC`) and for data that already gives an offset, such as `+01:00` in an ISO string.
- **The `repr()` of a `ZoneInfo` datetime doesn't show the offset,** only the zone's key. Print `dt.isoformat()` or `dt.utcoffset()` to see it.

## 140: Computing time differences

Subtracting two dates or datetimes gives a `datetime.timedelta`, a duration. You can also add a `timedelta` to a date or datetime, or subtract one from it.

1. Compute the difference between now and 5 February 1974 at midnight.
2. Get the number of whole days in that difference.
3. Get the total number of seconds in it.
4. Write a function `get_date_n_days_after_today(n)` that returns the date `n` days after today.
5. Write a function `get_date_n_days_before_today(n)` that returns the date `n` days before today.

| HINT: |
| :---- |
| `timedelta(days=n)` builds a duration of `n` days. A `date` plus a `timedelta` is another `date`. |

### Solution

- **`.seconds` is not the total.** A `timedelta` stores days, seconds and microseconds separately, and `.seconds` is only the part below one day, from 0 to 86,399. `total_seconds()` returns the whole duration in seconds, microseconds included, as a `float`.
- **A negative `timedelta` keeps `seconds` positive:** `timedelta(hours=-1)` is stored as `days=-1, seconds=82800`. Another reason to use `total_seconds()` rather than combining the parts yourself.

## 141: Falsy values and short-circuiting

`and` and `or` don't return `True` or `False`: they return one of their operands, and they evaluate the second operand only when they need it (*short-circuiting*).

- `x or y` returns `x` if it is truthy, else `y`. This makes it handy for defaults.
- `x and y` returns `x` if it is falsy, else `y`: it works like `y if x else x`.

1. Prompt the user for their name. Use `or` to fall back to `"stranger"` when they type nothing, and greet them.
2. Evaluate `x and y` with the pairs `True`/`False`, `5`/`0` and `"foo"`/`""`, in both orders. Show which operands get evaluated and what the expression returns.

```
>>> return_five
>>> return_zero
return_five() and return_zero() = 0
>>> return_zero
return_zero() and return_five() = 0
```

| HINT: |
| :---- |
| To see which operands Python evaluates, wrap each value in a function that prints something before returning it. `print(f"{expr = }")` prints the expression's text next to its value. |

### Solution

- **The result is an operand, not a `bool`:** `5 and 0` is `0` and `"foo" and ""` is `""`. Python converts to `bool` only to decide which operand to return, as in an `if` condition.
- **`input()` returns `""` on an empty line, never `None`,** so `input(...) or "stranger"` covers it. A name typed as spaces is truthy, though: use `input(...).strip() or "stranger"` to treat it as empty.

## 142: The `is` operator

`is` is the identity operator: `a is b` is `True` only when `a` and `b` are the same object. `==` checks whether two objects have equal values.

1. Create two strings with the value `"hello"`. Compare them with `==` and `is`.
2. Create two numbers with the value `5`. Compare them with `==` and `is`.
3. Create two variables with the value `True`. Compare them with `==` and `is`.
4. Create a `Person` class with a name and an age, and implement `__eq__`. Compare two instances with the same values, such as `Person("Jason", 53)`, with `==` and `is`. What changes if you remove `__eq__`?
5. Create two lists `[1, 2, 3]`. Compare them with `==` and `is`.

| HINT: |
| :---- |
| `print(f"{a == b = }, {a is b = }")` shows both results next to the expressions that produced them. |

### Solution

- **`"hello" is "hello"` and `5 is 5` are `True` only by accident.** CPython stores identical literals once in each compiled code object, interns identifier-like strings and caches small ints (up to 1024 on 3.15). Values built at runtime don't share the object: `s = "hel"; s + "lo" is "hello"` and `int("1025") is int("1025")` are both `False`. Use `is` only for singletons (`None`, `True`, `False`, enum members) and `==` for values. Python warns about `x is "literal"` with a `SyntaxWarning`.
- **Without `__eq__`, `==` falls back to `is`,** so two `Person`s with the same name and age are not equal. Defining `__eq__` also sets `__hash__` to `None`, which makes instances unhashable unless you define `__hash__` too.
- **Comparing with `True` is only a demonstration.** In real code write `if flag:`, not `if flag == True:` (Ruff's E712) or `if flag is True:`.

## 143: The `in` operator

`in` is the membership operator: `x in container` is `True` when the container holds `x`. `not in` is its negation.

1. Create a list and use `in` and `not in` to check whether it holds a given value.
2. Create a dictionary and use `in` to check whether it has a given key.

| HINT: |
| :---- |
| `in` on a dictionary already checks its keys, so you don't need `.keys()`. |

### Solution

- **`in` means something different for each container.** On a dict it checks the keys; use `.values()` to check the values, and `.items()` to check a `(key, value)` pair. On a string it checks for a substring: `"son" in "Jason"` is `True`.
- **Lists and tuples are searched one item at a time,** so `in` gets slower as they grow. Sets and dict keys use the hash, so a lookup takes about the same time at any size. Use a set when you check membership often.

## 144: The ternary operator

A conditional expression picks one of two values in a single expression:

```python
value_if_true if condition else value_if_false
```

1. Write a function `is_adult(age)` that uses the ternary operator to return `True` when `age` is 18 or over, and `False` otherwise.
2. Write `is_adult2(age)`, which returns the same result with a simpler expression.

| HINT: |
| :---- |
| A comparison such as `age >= 18` already evaluates to a `bool`. |

### Solution

- **`True if condition else False` is just `condition`.** Ruff flags it as SIM210. A ternary is worth it when the two values aren't the result of the test itself, such as `"adult" if age >= 18 else "minor"`.

## 145: A bunch of string methods

Strings are immutable, so string methods never change the string they're called on. They return a new string, a `bool` (the `is*()` methods), an index (`find()`) or a list of strings (`split()`).

| Method | Returns |
| :----- | :------ |
| `lower()`, `upper()` | A lowercase or uppercase copy |
| `title()` | A copy with the first letter of each word capitalized |
| `replace(old, new)` | A copy with every `old` replaced by `new` |
| `strip()` | A copy without leading and trailing whitespace |
| `sep.join(strings)` | The strings joined with `sep` between them |
| `split(sep)` | A list of the parts between each `sep`; on runs of whitespace if `sep` is omitted |
| `isalpha()` | `True` if the string is not empty and has only letters |
| `isalnum()` | `True` if the string is not empty and has only letters and digits |
| `isdecimal()` | `True` if the string is not empty and has only the digits 0-9 |
| `islower()`, `isupper()` | `True` if all its letters are lowercase, or uppercase |
| `startswith(prefix)`, `endswith(suffix)` | `True` if the string starts or ends with it |
| `find(sub)` | The index of the first `sub`, or `-1` if it isn't there |

Exercise each of these methods with at least one example. For the `is*()` methods, show one case that returns `True` and one that returns `False`.

### Solution

- **`strip(chars)` removes a set of characters, not a substring:** `"www.example.com".strip("w.moc")` is `'example'`. To remove an exact prefix or suffix, use `removeprefix()` and `removesuffix()`.
- **`find()` returns `-1` when the substring is missing,** and `-1` is a valid index, so `s[s.find(x)]` quietly returns the last character. Use `in` to test for a substring, and `index()` when it must be there: it raises `ValueError` instead.
- **`title()` capitalizes after any non-letter:** `"they're here".title()` is `"They'Re Here"`. Use `string.capwords()` to split on spaces only.

## 146: `len()` and `in` with strings

`len()` returns the length of a string, and `in` checks whether a string contains a substring.

1. Print the length of a plain string, and of strings with emojis such as 😱 and 🛩️.
2. Print the result of `"son" in "Jason Isaacs"`, and of an `in` check with emojis.

```
len("foo") = 3
len("😱") = 1
len("🛩️") = 2
```

| HINT: |
| :---- |
| `[hex(ord(c)) for c in s]` lists the code points that make up a string, and `unicodedata.name(c)` names each one. |

### Solution

- **`len()` counts code points, not the characters you see.** `"🛩️"` is U+1F6E9 SMALL AIRPLANE plus U+FE0F VARIATION SELECTOR-16, which asks for the emoji style. Skin tones (`"👍🏽"`, 2), emojis joined with zero-width joiners (`"👨‍👩‍👧"`, 5) and combining accents (`"e\u0301"` shows as `é`, 2) work the same way. The size in bytes is a third count: `len("🛩️".encode())` is 7.
- **`in` matches code points too,** so `"🛩" in "🛩️"` and `"e" in "e\u0301"` are both `True`.

## 147: Escaping characters within a string

Use an f-string to print an actor's name in double quotes:

```
"Florence" is an actor
```

| HINT: |
| :---- |
| A `"` ends a double-quoted string. Either quote the string with the other quote type, or escape the quote with a backslash. |

### Solution

- **Doubling only escapes braces:** `{{` and `}}` print `{` and `}` in an f-string. A doubled quote is not an escape in Python: `f""{name}""` is an empty f-string followed by `{name}` outside any string, which is a `SyntaxError`.
- **Prefer the other quote type to a backslash:** `f'"{name}" is an actor'`. Ruff flags `\"` inside a double-quoted string (Q003), and `ruff format` rewrites the string to whichever quote type needs fewer escapes.

## 148: Indexing and slicing

You can read a single character of a string by its index, or a range of characters with a slice, just as with a list.

Predict the result of each expression, then check your predictions with `assert`:

```python
name = "foobar"
name[0]
name[1]
name[-1]
name[-2]
name[0:2]
name[3:]
name[:2]
name[1:-1]
```

| HINT: |
| :---- |
| Indexes start at 0, and negative indexes count from the end: `-1` is the last character. A slice `[start:stop]` includes `start` but not `stop`. |

### Solution

- **A slice never raises `IndexError`:** `name[10]` raises, but `name[10:]` is `""` and `name[4:2]` is `""`. Python clips the bounds to the string.
- **A third number is the step:** `name[::2]` is `"foa"` and `name[::-1]` reverses the string, `"raboof"`.

## 149: Checking for alphanumeric strings with `isalnum()`

`s.isalnum()` returns `True` when `s` is not empty and every character in it is a letter or a digit.

Check what `isalnum()` returns for `"123@!"` and `"123asdf"`. Then try an empty string, a string with a space and one with an underscore.

### Solution

- **`isalnum()` accepts any Unicode letter or digit,** not only `A-Z`, `a-z` and `0-9`: `"café"`, `"²"` and the Arabic digit `"٣"` all return `True`. To accept only ASCII, check `s.isascii() and s.isalnum()`.
- **`_` is not alphanumeric,** so `isalnum()` can't validate identifiers or usernames that allow it. Use `str.isidentifier()` or a regular expression.

## 150: Checking for letters only with `isalpha()`

`s.isalpha()` returns `True` when `s` is not empty and every character in it is a letter.

Check what `isalpha()` returns for `"Homework"` and `"CS101"`. Then try an empty string and a name with a space, such as `"Ana María"`.

### Solution

- **Letters are Unicode letters,** so `"María".isalpha()` is `True`. But spaces, hyphens and apostrophes are not letters: `"Ana María"`, `"Jean-Luc"` and `"O'Brien"` all return `False`. Don't use `isalpha()` alone to validate people's names.

## 151: Checking for numbers with `isnumeric()`

`s.isnumeric()` returns `True` when `s` is not empty and every character in it has a numeric value.

1. Ask for the user's age and print the year they were born. Use `isnumeric()` to reject input that isn't a number.
2. Check what `isnumeric()` returns for a decimal number (`"1.23"`), a number in scientific notation (`"1e3"`) and a negative number (`"-123"`).

```
Enter your age: 30
You were born in 1996.
```

### Solution

- **`isnumeric()` accepts more than `int()` does.** Superscripts (`"²"`), fractions (`"½"`) and Roman numerals (`"Ⅻ"`) are numeric, so they pass the check and then make `int()` raise `ValueError`. `isdecimal()` matches the digits `int()` accepts, but the reliable way is to call `int()` and catch `ValueError` (see 152).
- **Signs, decimal points and exponents are not numeric characters,** so `"-123"`, `"1.23"` and `"1e3"` all return `False`, although `int()` or `float()` can parse them.

## 152: Converting strings to numbers

`int(text)` and `float(text)` build a number from a string, and raise `ValueError` when the string isn't one.

Ask the user for a number and convert it. Use a `try`/`except`/`else` block: handle the `ValueError` in `except`, and use the number in `else`.

```
Type a number of your choice: 3.5
num = 3.5 (float)
Type a number of your choice: abc
Could not convert: could not convert string to float: 'abc'
```

### Solution

- **`int()` doesn't accept a decimal string:** `int("3.5")` raises `ValueError`. To get an `int` for `"42"` and a `float` for `"3.5"`, try `int()` first and fall back to `float()`.
- **`float()` accepts more than digits:** surrounding whitespace (`" 3.5 "`), underscores (`"1_000"`), exponents (`"1e3"`), and also `"nan"` and `"inf"`. Use `math.isfinite()` to reject the last two when you need a real number.

## 153: Concatenating f-strings into a single string

Given this dictionary of font settings:

```python
settings = {
    "font_size": "large",
    "font": "Arial",
    "color": "black",
    "align": "center",
}
```

Build the following string from several f-strings:

```
font-size=large, font=Arial, color=black, align=center
```

| HINT: |
| :---- |
| Python joins string literals that sit next to each other, f-strings included: `"a" "b"` is `"ab"`. Wrap them in parentheses to spread them over several lines. |

### Solution

- **Adjacent literals are joined when the code is compiled,** with no `+` and no runtime cost. The same rule turns a missing comma in a list into a silent bug: `["a" "b", "c"]` has two items, `"ab"` and `"c"`. Ruff flags it as ISC001 when the strings are on one line.
- **For any number of keys,** build the parts in a generator and join them: `", ".join(f"{key.replace('_', '-')}={value}" for key, value in settings.items())`.

## 154: Truthiness rules

Any object can be used where Python expects a `bool`, such as in an `if` or with `and`/`or`. Python then tests its *truth value*: the object is *truthy* or *falsy*.

- Numbers are falsy only when they are zero: `0`, `0.0`, `0j`.
- Strings are falsy only when empty: `""`.
- Lists, tuples, sets and dictionaries are falsy only when empty.
- `None` is always falsy.

`isinstance(value, bool)` checks whether a value *is* a `bool`, which is different from what it tests as.

Write a program that shows each rule with a falsy and a truthy example, and prints the type and truth value of each:

```
arg = 0 of type int is False
arg = '' of type str is False
arg = [''] of type list is True
```

| HINT: |
| :---- |
| `bool(value)` returns the truth value that `if value:` would use. |

### Solution

- **Some truthy values look empty:** `"0"`, `" "`, `[""]` and `float("nan")` are all truthy. Only zero, empty containers, `None` and `False` are falsy, plus objects whose `__bool__` returns `False` or whose `__len__` returns `0`.
- **`bool` is a subclass of `int`:** `isinstance(True, int)` is `True` and `True + True` is `2`, but `isinstance(1, bool)` is `False`. To accept a number but not a `bool`, check for `bool` first.

## 155: `any()` and `all()`

`any()` and `all()` take an iterable and test the truth value of its items:

- `any(items)` returns `True` if at least one item is truthy.
- `all(items)` returns `True` if every item is truthy.

Write a program that shows when each returns `True` and `False`, including with an empty iterable.

| HINT: |
| :---- |
| Pass a generator expression to test a condition on each item: `any(n > 10 for n in numbers)`. |

### Solution

- **An empty iterable:** `any([])` is `False`, because no item is truthy, and `all([])` is `True`, because no item is falsy. Check for emptiness yourself when "all of nothing" shouldn't count as a pass.
- **Pass a generator, not a list:** `any(n > 10 for n in numbers)` stops at the first match, while `any([n > 10 for n in numbers])` builds the whole list first. Ruff flags the list version as C419.
- **They always return a `bool`,** unlike `or` and `and`, which return one of their operands (see 141).

## 156: Hello, enums

An enum is a class whose members are named constants: readable names bound to fixed values.

1. Create an enum `State` with the members `DISABLED`, with value `0`, and `ENABLED`, with value `1`.
2. Get a member in three ways: by attribute (`State.ENABLED`), by value (`State(1)`) and by name (`State["ENABLED"]`).
3. Read a member's value with `.value`.
4. Use `list()` to get all the members, and `len()` to count them.

```
State.ENABLED = <State.ENABLED: 1>
State(1) = <State.ENABLED: 1>
State['ENABLED'] = <State.ENABLED: 1>
```

### Solution

- **A member is not its value:** `State.DISABLED == 0` is `False`, and every member is truthy, even `State.DISABLED`, whose value is `0`. Compare members with `is`, since each member is a single object, or compare `.value`. `IntEnum` makes members compare equal to their `int` values when you need that.
- **Lookups fail differently:** `State(5)` raises `ValueError` and `State["X"]` raises `KeyError`. `.name` gives back the string that `State[...]` takes.

## 157: Emulating constants with enums

Python has no constants: any name can be rebound. An `Enum` member, though, can't be reassigned.

1. Define an `Enum` named `Constants` with the members `WIDTH`, with value `1024`, and `HEIGHT`, with value `768`, and print their values.
2. Show that assigning to `Constants.WIDTH` fails.
3. Compare this with the naming convention, a module-level `WIDTH = 1024` in capitals: what stops someone from changing each one?

```
Constants.WIDTH.value = 1024
Constants.HEIGHT.value = 768
Expected exception: cannot reassign member 'WIDTH' (AttributeError)
```

### Solution

- **`typing.Final` is the usual answer:** `WIDTH: Final = 1024` keeps the plain value, so you don't need `.value`, and the type checker reports any reassignment. Pyrefly says `Cannot assign to variable WIDTH because it is marked final`. The check is static: at runtime, the value can still be changed.
- **Enums are for related choices, not unrelated constants:** members with equal values become aliases. With `WIDTH = 1024` and `HEIGHT = 1024`, `Constants.HEIGHT is Constants.WIDTH` is `True` and `len(Constants)` is `1`.

## 158: Using `input()` and `getpass()`

`input()` reads a line from the user and shows what they type. `getpass.getpass()` reads a line without showing it, for passwords and other secrets.

Write a program with a vault of usernames and secrets. Ask for a username with `input()` and its secret with `getpass()`, and keep asking until both are right or the user runs out of attempts. After the last failed attempt, tell the user that the account is locked.

```
Try 1/3:
Type your username: inma
Type your favorite color (hidden):
Hello, inma! You're in!
```

| HINT: |
| :---- |
| A `for` loop's `else` block runs only when the loop ends without `break`: that is, when every attempt failed. |

### Solution

- **`getpass()` needs a terminal to hide the input.** With piped input, as in a script or a test, it emits `GetPassWarning: Can not control echo on the terminal` and falls back to a normal, echoing read.
- **Real code doesn't store secrets in plain text:** it stores a salted hash, such as one from `hashlib.scrypt()`, and compares with `hmac.compare_digest()`, which takes the same time however many characters match.

## 159: How Python passes arguments

Python passes every argument as a reference to an object, by assignment: the parameter becomes a new name for the caller's object. So what a function does to the object depends on whether it *mutates* it or *rebinds* the parameter.

Write a function that receives an argument, prints its value and `id()`, changes it, and prints them again. Call it with an `int`, a `str`, a `tuple`, a `list` and an instance of a `Person` class of your own, and print the value and `id()` before and after each call.

```
Before: arg = 5 (0x103939548)
>>> Received: arg = 5 (0x103939548)
>>> Returned: arg = 10 (0x1039395e8)
After: arg = 5 (0x103939548)
```

| HINT: |
| :---- |
| Also pass a `list` and rebind it inside the function with `arg = [...]`. Does the caller see the change? |

### Solution

- **Python isn't pass-by-reference:** assigning to a parameter, as `arg *= 2` on an `int` does, rebinds only the local name. The caller's variable never changes and nothing is "restored". Only mutation (`arg[1] = ...`, `arg.name = ...`) reaches the caller.
- **Immutable types only feel like pass-by-value:** they have no methods that mutate them, so every "change" is a rebinding.
- **`id()` is a memory address only in CPython:** the language promises only that it's unique among objects that exist at the same time.

## 160: Returning multiple values

A function returns several values by returning one tuple, and the caller can unpack that tuple into separate names.

Write a function that returns three values, and unpack its result into three variables in the caller:

```python
first, second, third = get_values()
```

| HINT: |
| :---- |
| Also try unpacking the result into two names, and into `first, *rest`. What happens in each case? |

### Solution

- **The commas make the tuple, not the parentheses:** `return a, b, c` and `return (a, b, c)` both return a single tuple.
- **For more than two or three values, return a `NamedTuple` or a `@dataclass`:** the caller then reads `stats.mean` instead of remembering what `stats[2]` holds.

## 161: Nested functions and `nonlocal`

A function defined inside another one can read the outer function's variables. To assign to one of them, it must declare it with `nonlocal`.

Write a function `count()` that sets a variable `count` to 0, defines a nested function that increments `count` and returns its new value, and returns that nested function. Call the returned function a few times from `main()`:

```
cnt() = 1
cnt() = 2
cnt() = 3
```

| HINT: |
| :---- |
| Remove the `nonlocal` line and run it again. Then call `count()` twice: do the two counters share their value? |

### Solution

- **Without `nonlocal`, `count += 1` raises `UnboundLocalError`:** any assignment in a function makes the name local to it, so the nested function tries to read a local `count` that has no value yet.
- **Reading and mutating don't need `nonlocal`:** only rebinding the name does. A nested function can call `items.append(x)` on an outer list without it.
- **Each call to the outer function creates a new closure:** two counters keep separate values.

## 162: Keyword-only parameters with `*`

A bare `*` in a signature makes every parameter after it keyword-only: callers must pass it by name. `list.sort()` is declared as `sort(*, key=None, reverse=False)`, so `numbers.sort(reverse=True)` works and `numbers.sort(None, True)` doesn't.

1. Sort a list of numbers with no arguments, with `reverse=True`, and with positional arguments. Check that the last one fails.
2. Write a `Task` class whose initializer takes a title, a description and an urgency. Outside the class, write `complete_task(task, *, note="")`, which sets the task's status to `"completed"` and stores the note. Complete a task and print it before and after:

```
Before: Task(title='dinner', description='prepare dinner', urgency=2, status=<TaskStatus.PENDING: 'pending'>, completion_note='')
After: Task(title='dinner', description='prepare dinner', urgency=2, status=<TaskStatus.COMPLETED: 'completed'>, completion_note="tasted it and it's delicious")
```

| NOTE: |
| :---- |
| *Parameters* are the names in a function's definition; *arguments* are the values passed when calling it. |

| HINT: |
| :---- |
| Also call `complete_task(task, "a note")`. What error do you get, and why is it better than silently accepting it? |

### Solution

- **Keyword-only parameters don't need a default:** `def complete_task(task, *, note)` makes `note` required *and* keyword-only.
- **`/` is the opposite of `*`:** parameters before it are positional-only, as in `len(obj, /)`.

## 163: Mutable default arguments

Write a `Task` class with a title, a description and an urgency, and a function `complete_task(task, group=[])` that marks the task as completed, appends its title to `group` and returns `group`. The default `[]` is meant to give each call a new empty list when the caller doesn't pass one.

Create three tasks, `Homework`, `Videogames` and `Movies`, and print each returned group with its `id()`:

1. Complete `Homework`, passing a list `boring_tasks = []`.
2. Complete `Videogames` without passing a list.
3. Complete `Movies` without passing a list.

```
group1 = ['Homework'] (0x1080eabc0)
group2 = ['Videogames'] (0x10810e380)
group3 = ['Videogames', 'Movies'] (0x10810e380)
```

Explain why `Videogames` shows up in the third group, then fix `complete_task()` so that each call without a list gets its own new list.

| HINT: |
| :---- |
| Print `complete_task.__defaults__` before and after the calls. Then try an immutable default, such as `group: tuple[str, ...] = ()` with `group += (task.title,)`: does it have the same problem? |

### Solution

- **A default value is evaluated once, when the `def` statement runs**, not on every call. Python stores that object in `complete_task.__defaults__`, and every call that omits `group` gets *that same object*. That's why the second and third groups have the same `id()`.
- **The default is shared, so mutating it leaks into later calls.** `group.append(...)` changes the shared list in place, so the next call starts from a list that already holds `Videogames`.
- **Immutable defaults are shared too, but they can't be changed.** `group += (task.title,)` on a tuple, or `n += 1` on an `int`, *rebinds* the local name to a new object, as in exercise 159. The default object in `__defaults__` stays as it was, so the next call starts clean.
- **The fix: default to `None` and create the object inside the function:** `if group is None: group = []`. Use `is None`, not `if not group:`. Otherwise an empty list the caller passes in is falsy, gets replaced by a new list, and the caller's list never sees the append.
- **Dataclasses have the same issue with fields:** `items: list[str] = []` raises a `ValueError`; use `field(default_factory=list)`.

## 164: Partial functions

A generic function with many parameters gets verbose when most calls repeat the same arguments. Write `run_stats_model(dataset, model, output_path)`, which returns some statistics (a placeholder is fine), and call it for several datasets:

```python
run_stats_model("dataset_a1", "model_a", "project_a/stats/")
run_stats_model("dataset_a2", "model_a", "project_a/stats/")
run_stats_model("dataset_b1", "model_b", "project_b/stats/")
```

Remove the repetition in two ways:

1. A wrapper function, `run_stats_model_a(dataset)`, that calls `run_stats_model()` with the model and the path fixed, and returns its result.
2. `functools.partial()`, which builds the same kind of function without writing a `def`.

| HINT: |
| :---- |
| A `partial` object exposes what it fixed in `.func`, `.args` and `.keywords`. Also try passing the model again when you call it, by name and by position. |

### Solution

- **Arguments fixed by keyword can still be overridden by keyword:** `run_a("d", model="model_b")` uses `model_b`. Passing it by position instead raises `TypeError: ... got multiple values for argument 'model'`.
- **`partial()` doesn't copy the fixed arguments:** if you fix a mutable object, every call shares it, as with the mutable defaults in exercise 163.

## 165: Adding a default value with `partial`

`partial()` can give a parameter a default value that the original function doesn't have. Use it to build `square()` from the built-in `pow(base, exp)`, and test it:

```
square(5) = 25
```

| HINT: |
| :---- |
| Call `square(5, exp=3)`. Then try building `square` with `partial(pow, 2)` instead. What does each one return? |

### Solution

- **An argument fixed by keyword is only a default:** `square(5, exp=3)` returns `125`. To really lock the exponent, write a function: `def square(x): return x ** 2`.
- **Positional arguments are fixed from the left:** `partial(pow, 2)` fixes `base`, not `exp`, so it computes powers of two: `partial(pow, 2)(5)` is `32`.

## 166: Memoization with `@cache`

*Memoization* stores a function's results by argument, so a repeated call returns the stored result instead of computing it again. The `@cache` decorator from `functools` adds it to any function.

Write a recursive `fib(n)` that returns the n-th Fibonacci number, and time how long it takes to compute the first 40 with `time.perf_counter()`. Then write a version decorated with `@cache` and time it too. What's the difference?

```
fib_recursive, first 40: 8.201 s
fib_recursive_cached, first 40: 22.375 µs
```

| HINT: |
| :---- |
| A function decorated with `@cache` has `.cache_info()` and `.cache_clear()`. Print the first after the timing: how many calls were hits? |

### Solution

- **Why it's so much faster:** the plain recursive version computes the same values over and over. `fib(40)` calls `fib(38)` twice, `fib(37)` three times, and so on, so the work grows exponentially. With `@cache`, each `n` is computed once: 40 misses, and every other call is a hit.
- **`cache(fib)` doesn't speed up the recursion:** the recursive calls inside `fib` look up the global name `fib`, which is still the uncached function, so only the outer call is stored. That's why the cached version is a separate function decorated with `@cache`, or the same name rebound: `fib = cache(fib)`.
- **The cache lives as long as the program:** a second timing measures cache lookups, not the computation. Call `.cache_clear()` before timing again.
- **Arguments must be hashable,** because they're used as dictionary keys, and the cache grows without limit. Use `@lru_cache(maxsize=...)` to cap it.

## 167: Function overloading with `@singledispatch`

Python has no function overloading, but `@singledispatch` from `functools` gets close: you write one base function and register an implementation for each type, and Python picks one by the type of the first argument.

Write a function `process(data)` that prints the data when it's a `str`, an `int` or a `list`, and prints its type name otherwise:

```
data = 'hello'
data = 55
data = ['hello', 55]
type = dict
```

| HINT: |
| :---- |
| The base function, decorated with `@singledispatch`, is the fallback. Register the other implementations with `@process.register`, and give the type in the first parameter's annotation. |

### Solution

- **Don't give an implementation the base function's name:** `@process.register` returns the plain function, so `def process(...)` rebinds `process` to it and the dispatcher is gone. Every call then runs that implementation, whatever the type. Name implementations `_`, since you only ever call the base name.
- **Dispatch follows the class hierarchy:** `bool` is a subclass of `int`, so `process(True)` uses the `int` implementation. Register `bool` separately to treat it differently. `process.dispatch(bool)` shows which implementation a type gets.
- **Register plain classes:** `list[str]` isn't a class, so annotating with it raises `TypeError`. Use `list`. Since 3.11, a union such as `str | int | list` registers each type.
- **Only the first argument counts:** for methods, where the first argument is `self`, use `functools.singledispatchmethod`.

## 168: Ignoring positional arguments with `*_`

A parameter `*_` accepts any number of positional arguments and signals that the function doesn't use them. It's common in callbacks that must accept arguments they don't need.

Write a function `foo(*_)`, and call it with no arguments, with one, and with several. Then call it with a keyword argument:

```
>>> foo()
>>> foo()
>>> foo()
As expected: foo() got an unexpected keyword argument 'rebuild'
```

| HINT: |
| :---- |
| What would you add to the signature so that `foo(rebuild=True)` is ignored too? |

### Solution

- **`_` is a normal name:** inside the function, `_` is a tuple with the arguments. Naming it `_` is only a convention that tells readers, and linters, that it's unused on purpose.
- **`**_` ignores keyword arguments:** `def foo(*_, **_kwargs)` accepts any call. Two parameters can't share a name, so the second needs its own name, such as `_kwargs`.
- **A typical use is a callback with a fixed signature:** `signal.signal()` calls its handler with `(signum, frame)`, so `def on_exit(*_)` accepts both when it needs neither.
- **`Callable[[int, str, bool], None]` means three *positional* arguments:** a callback whose `bool` is keyword-only (after a `*`) doesn't match it, and calling it positionally raises `TypeError`. Describing keyword parameters in a callback type needs a `typing.Protocol` with a `__call__` method.

## 169: Using `...` (`Ellipsis`)

`...` is a built-in constant, `Ellipsis`. It has three common uses around functions:

```python
def fn_stub() -> None: ...                   # 1. placeholder body
numbers: tuple[int, ...]                     # 2. a tuple of any length
def fn(a: int, b: int, foo: Callable[..., int]) -> None: ...  # 3. any arguments
```

1. Write `fn_stub()` with `...` as its body. Does the module still run? What does calling it return?
2. Use `tuple[int, ...]` in a type hint, and check that a tuple of 0, 1 or 2 ints is accepted and a tuple of strings is rejected by the type checker.
3. Write `fn(a, b, foo)`, with `foo` typed as `Callable[..., int]`, and call it with a function.

| HINT: |
| :---- |
| With `Callable[..., int]`, try calling `foo` with arguments it can't take. Does the type checker notice? |

### Solution

- **`...` is a value, not syntax for "nothing":** `... is Ellipsis` is `True`. As a function body, it's an expression statement that does nothing, so the function returns `None`. A docstring alone is also a valid body.
- **`tuple[int, ...]` vs `tuple[int, int]`:** the first is any number of ints, the second exactly two. `list[int]` needs no `...`, because a list type never fixes its length.
- **`Callable[..., int]` turns off argument checking:** the type checker accepts any call to `foo`, right or wrong, and only checks that it returns an `int`. Use it only when the arguments really vary; otherwise list them, as in `Callable[[int, int], int]`.

## 170: Ranges with a step

Create a range of the numbers from 0 to 100 (excluded) in steps of 10, and print them in a loop:

```
0
10
...
90
```

### Solution

- **`range()` takes positional arguments only:** `range(0, 100, step=10)` raises `TypeError: range() takes no keyword arguments`. Many built-ins have positional-only parameters, written `range(start, stop, step, /)` in their signature. With a step, you also have to give `start`, even when it's 0.
- **A step beats filtering:** `range(0, 10, 2)` yields the even numbers directly, without generating every number and testing `n % 2 == 0`, as in 065.

## 171: `enumerate()` in loops

Loop over the numbers from 50 to 55 (excluded) and print each one with its position, using `enumerate()`:

```
0: 50
1: 51
2: 52
3: 53
4: 54
```

### Solution

- **`enumerate()` replaces `range(len(...))`:** it yields `(index, item)` pairs from any iterable, including ones that have no `len()`, such as generators. `enumerate(items, start=1)` counts from 1.

## 172: `break` and `continue`

`break` leaves the loop, and `continue` skips the rest of the current iteration and goes to the next one.

Loop over `[1, 2, 3, 4, 5]` and:

- skip the items divisible by 3,
- stop at 4,
- print every other item:

```
processing n = 1
processing n = 2
```

### Solution

- **Loops have an `else` block that runs only if the loop ends without `break`:** it's the idiomatic way to handle "searched everything and found nothing", without a flag variable. With a stop value that isn't in the list, the `else` would run.
- **`break` only leaves the innermost loop:** to leave nested loops at once, move them into a function and `return`.

## 173: Global variables

A variable assigned outside any function is a *global* (module-level) variable. Any function can read it, but assigning to it inside a function creates a new local variable instead, unless the function declares the name with `global`.

Write a program with a global variable `name`, and:

1. Read it and change it outside any function.
2. Read it inside `main()`.
3. Try to assign to it inside a function. What happens, and what happens to the reads before the assignment?
4. Write `update_global()`, which assigns to it using `global`, call it from `main()`, and check the new value.

| HINT: |
| :---- |
| Put step 3 in its own function that prints `name` and then assigns to it, and call it inside a `try`. |

### Solution

- **An assignment anywhere in a function makes the name local to the whole function:** Python decides this when it compiles the function, so a read *before* the assignment fails with `UnboundLocalError: cannot access local variable 'name' where it is not associated with a value`. It doesn't fall back to the global.
- **Mutating doesn't need `global`; only rebinding does:** a function can call `items.append(x)` on a global list without declaring it, as with `nonlocal` in 161 and the mutate-vs-rebind rule in 159.
- **Name globals that change in lowercase:** UPPER_CASE tells readers a name is a constant. A global that `update_global()` rebinds isn't one.
- **Prefer parameters and return values to `global`:** a function that rebinds a global is harder to test and reason about. Ruff flags it as PLW0603, which is fine to silence in an exercise about `global`.

## 174: `nonlocal` variables

A nested function can read the variables of the function that contains it. To assign to one of them, it must declare the name with `nonlocal`, which works like `global`, but for the enclosing function's scope.

Write a function `say_hello()` that sets `name = "Charlize"` and defines two nested functions:

- `read_name()`, which prints `name` and returns it, with no declaration;
- `update_name()`, which appends `" Theron"` to `name` using `nonlocal`, and returns it.

Call both from `say_hello()`, then print `name` and the value `update_name()` returned, with their `id()`s:

```
read_name: name = 'Charlize'
update_name: before -> name = 'Charlize'
update_name: after -> name = 'Charlize Theron'
say_hello: After update: message = 'Charlize Theron' (0x105a4acb0); name = 'Charlize Theron' (0x105a4acb0)
```

| HINT: |
| :---- |
| Remove the `nonlocal` line and run it again. Which line fails, and why? |

### Solution

- **Without `nonlocal`, `name += " Theron"` raises `UnboundLocalError`:** the assignment makes `name` local to `update_name()`, so the read that `+=` does first finds no value. Reading alone, as in `read_name()`, needs no declaration.
- **`nonlocal` looks only in enclosing functions, never in the module:** at module level there's no enclosing function, so `nonlocal x` is a `SyntaxError: no binding for nonlocal 'x' found`. Use `global` for module-level names (173).
- **Same `id()` doesn't mean "alias":** `message` and `name` refer to the same string because `update_name()` returned it, but they're still two names. Rebinding one later doesn't change the other.
- 161 uses the same mechanism to keep a counter in a closure.

## 175: Hello, decorators

A decorator is a function that takes a function and returns a new one, usually an inner *wrapper* that runs some code around the original call. Writing `@logtime` above a `def` applies it:

```python
def logtime(func):
    def wrapper():
        # ... before the call ...
        result = func()
        # ... after the call ...
        return result
    return wrapper

@logtime
def greet_me():
    print("Hello to you!")
```

Write a decorator `@announce` that prints the name of the function it decorates each time that function is called. Apply it to `say_hello()`:

```
>>> say_hello() has been called
Hello, world!
```

Then apply it to `greet(name: str)` and call `greet("Inma")`. What error do you get, and why?

| HINT: |
| :---- |
| A function's name is in its `__name__` attribute. |

### Solution

- **`@announce` is shorthand for `say_hello = announce(say_hello)`:** after decoration, the name `say_hello` refers to `wrapper`, so calling `say_hello()` runs `wrapper()`, which calls the original.
- **`greet("Inma")` raises `TypeError: announce.<locals>.wrapper() takes 0 positional arguments but 1 was given`:** the call goes to `wrapper`, which accepts no arguments. 176 fixes it with `*args` and `**kwargs`.
- **Precise type hints catch it earlier:** with `fn: Callable[[], None]` instead of a bare `Callable`, the type checker rejects `@announce` on `greet` before the program runs.
- **The wrapper hides the original's metadata:** `say_hello.__name__` is now `'wrapper'`. 180 fixes that with `@functools.wraps`.

## 176: Decorating functions with arguments

The decorator in 175 fails on functions that take arguments, because its wrapper accepts none. A wrapper that takes `*args` and `**kwargs` and passes them on works for any function:

```python
def logtime(func):
    def wrapper(*args, **kwargs):
        # ... before the call ...
        result = func(*args, **kwargs)
        # ... after the call ...
        return result
    return wrapper
```

Rewrite `@announce` that way, and apply it to three functions: `say_hello()`, `greet(name: str)` and `get_greeting(name: str, age: int) -> str`, which returns its message instead of printing it:

```
>>> say_hello() invoked
Hello, world!
>>> greet() invoked
Hello to Alice!
>>> get_greeting() invoked
get_greeting('Bob', 18) = 'Hello to Bob who is 18 years old.'
```

| HINT: |
| :---- |
| Add type hints to `announce` too. After decoration, should `get_greeting` still accept only a `str` and an `int`, and still return a `str`? |

### Solution

- **The wrapper must return the result:** without `return func(*args, **kwargs)`, every decorated function returns `None`, and `get_greeting()` loses its message.
- **Type a decorator with a `ParamSpec`:** `Callable[P, R]` in and out keeps the decorated function's exact signature, so the type checker still checks every call:

  ```python
  def announce[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
      def wrapper(*args: P.args, **kwargs: P.kwargs) -> R: ...
  ```

  `*args: object, **kwargs: object` or `Callable[..., object]` also type-check, but they erase the signature: wrong arguments go unnoticed, and callers get back an `object`. `Callable[[object, ...], None]` isn't valid at all, because `...` in a `Callable` can only stand alone.

## 177: Timing a function with a decorator

Write a decorator `@logtime` that prints how long each call to the decorated function takes. Apply it to two functions that simulate work with `time.sleep()`:

- `run_with_random_delay()`, which sleeps for a random 1 to 5 seconds and returns the delay;
- `run_with_delay(min_wait, max_wait, *, label=None, verbose=False)`, which sleeps for a random time between `min_wait` and `max_wait`, and prints `label` and the delay when `verbose` is true.

```
Simulating workload for 3.633 seconds
done!
>>> run_with_random_delay() took 3638.123 ms
```

| HINT: |
| :---- |
| Measure with `time.perf_counter()`, and type the decorator with a `ParamSpec`, as in 176. |

### Solution

- **Use `time.perf_counter()` for durations:** it's a monotonic clock with the highest available resolution. `time.time()` follows the system clock, which can jump when it's adjusted.
- **Log in a `finally` block:** if the decorated function raises, code after the call never runs, so the slow call that failed is never logged. Wrapping the call in `try`/`finally` logs it either way, and the exception still propagates.
- **Return the wrapped function's result:** otherwise `run_with_random_delay()` loses its delay. The decorator must stay invisible to callers.

## 178: A generic `@monitor` decorator

Write a decorator `@monitor` that prints `>>> <name> invoked` before the call and `>>> <name> complete` after it, and returns the function's result. Apply it to both functions from 177: `run_with_random_delay()`, which returns its delay, and `run_with_delay(min_wait, max_wait, *, label=None, verbose=False)`.

```
>>> run_with_random_delay invoked
>>> run_with_random_delay complete
run_with_random_delay() worked for 3.524 s
>>> run_with_delay invoked
(2.5, 3.5): Processing for 2.830 s
>>> run_with_delay complete
```

### Solution

- **One wrapper fits every signature:** `*args: P.args, **kwargs: P.kwargs` forwards positional and keyword-only arguments alike, so the same decorator works on both functions.
- **Decide what "complete" means when the function raises:** code after the call doesn't run if it raises, so `complete` is printed only on success. Use `try`/`finally` to print it in both cases, or an `except` block that prints `failed` and re-raises.

## 179: Decorators with arguments

A decorator always receives exactly one argument: the function. To give it options of its own, add one more level: a *decorator factory* takes the options and returns the decorator:

```python
def repeat(times):               # factory: takes the options
    def decorator(func):         # decorator: takes the function
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def ping(): ...
```

Write a `@monitor(label=None)` decorator that prints a marker before and after each call, prefixed with the label when there is one:

```
>>> About to call say_hello()
Hello, world!
>>> say_hello() call completed
>>> dbg: About to call greet_me()
Hello, Inma!
>>> dbg: greet_me() call completed
```

### Solution

- **`@monitor(label="dbg")` is `greet_me = monitor(label="dbg")(greet_me)`:** the factory runs once, when the `def` runs, and returns the real decorator, which then receives the function.
- **A plain factory needs the parentheses, even with no arguments:** `@monitor` without them passes the function as `label`, and calling the result fails with `TypeError: monitor.<locals>.decorator() missing 1 required positional argument: 'fn'`. With `label` typed as `str | None`, the type checker reports the mistake before the program runs. To allow both forms, as `@dataclass` does, take an optional positional-only `fn` and a keyword-only `label`. Return `decorator(fn)` when `fn` is given and `decorator` otherwise, and add two `@overload`s so each form keeps its type.
- **A type alias keeps the factory's signature readable:**

  ```python
  type Decorator[**P, R] = Callable[[Callable[P, R]], Callable[P, R]]

  def monitor[**P, R](label: str | None = None) -> Decorator[P, R]: ...
  ```

## 180: Preserving metadata with `functools.wraps`

A decorator replaces the function with its wrapper, so the function's name, docstring and other metadata are the wrapper's from then on.

Write a `@monitor` decorator like the one in 178, and a second version whose wrapper is decorated with `@functools.wraps(fn)`. Apply the first to `say_hi()` and the second to `say_hello()`, and print each function's `__name__` and `__doc__`:

```
say_hi.__doc__ = 'Print marker, call function, print marker.'
say_hi.__name__ = 'wrapper'
say_hello.__doc__ = 'Print a canned Hello! message.'
say_hello.__name__ = 'say_hello'
```

### Solution

- **`@functools.wraps(fn)` copies `fn`'s metadata onto the wrapper:** `__module__`, `__name__`, `__qualname__`, `__doc__`, the annotations and the type parameters. It also sets `__wrapped__`, which points to the original function.
- **Lost metadata breaks tools, not only docs:** logs and tracebacks show `wrapper`, `help()` shows the wrong docstring, and `inspect.signature(say_hi)` reports `(*args, **kwargs)` instead of `()`. With `wraps`, `inspect.signature()` follows `__wrapped__` and reports the original signature.
- **Use it in every decorator:** it costs one line and nothing changes for callers.

## 181: `functools.wraps` in a decorator with arguments

Write a decorator factory `@monitor(msg)`, as in 179, that prints a marker with `msg` before and after each call, and preserves the decorated function's metadata with `@functools.wraps`. Apply it to `say_hi()`, call it, and print its `__name__` and `__doc__`:

```
>>> dbg: say_hi(): before
Hi!
>>> dbg: say_hi(): after
say_hi.__name__ = 'say_hi'
say_hi.__doc__ = "Print a canned 'Hi!' message."
```

### Solution

- **`@functools.wraps(fn)` goes on the innermost function:** the wrapper is what replaces `fn`, so that's the function that needs `fn`'s metadata. `fn` only exists inside `decorator`, one level below the factory, so `wraps` can't go on the factory or on `decorator` itself.

## 182: Hello, `type()`

`type(obj)` returns the class of an object. Print the type of an `int`, a `str`, a `tuple` and an instance of a `Person` class of your own:

```
type(n) = <class 'int'>
type(s) = <class 'str'>
type(t) = <class 'tuple'>
type(p) = <class '__main__.Person'>
```

### Solution

- **To check a type, prefer `isinstance()` to comparing `type()`:** `isinstance()` also accepts subclasses. `type(True) is int` is `False`, because `bool` is a subclass of `int`, but `isinstance(True, int)` is `True`.
- **Classes are objects too:** `type(Person)` is `<class 'type'>`, and `type(p).__name__` is `'Person'`.

## 183: Hello, `dir()`

`dir(obj)` returns a sorted list of the names of an object's attributes and methods. Print it for a string:

```
['__add__',
 '__class__',
 ...
 'capitalize',
 'casefold',
 ...]
```

| HINT: |
| :---- |
| Most of the list is dunder names. How would you print only the public ones? |

### Solution

- **Call `dir(s)`, not `s.__dir__()`:** dunder methods are hooks for built-ins to call, as `len(x)` calls `x.__len__()`. `dir()` also sorts the names, while `__dir__()` returns them in internal order.
- **`dir()` lists the interesting names, not necessarily all of them:** a class can customize the list with `__dir__()`, and attributes created dynamically, with `__getattr__()`, don't appear. With no argument, `dir()` lists the names in the current scope.

## 184: The full `try` statement

A `try` statement can have several `except` clauses, an `else` and a `finally`:

```python
try:
    ...                         # code that might raise
except ZeroDivisionError as e:
    ...                         # runs if that exception was raised
except TypeError as e:
    ...
else:
    ...                         # runs only if nothing was raised
finally:
    ...                         # always runs, last
```

Write `divide(dividend, divisor)`, which divides without checking its arguments and handles a zero divisor and arguments that aren't numbers. Put some logic in `else` and `finally` too, and call it in all three cases:

```
 >> Arguments and their values checked out: returning <<
 >> divide() completed its execution <<
divide(5, 2) = 2.5
Attempted to divide by zero: division by zero (ZeroDivisionError)
 >> divide() completed its execution <<
divide(1, 0) = None
```

### Solution

- **`finally` runs even when the `try` or `else` returns:** the value is computed first, then `finally` runs, then the function returns. That's why its message is printed before the caller prints the result.
- **Put in `else` the code that shouldn't be protected:** an exception raised in `else` isn't caught by the `except` clauses above it, so they only catch errors from the code they were written for.
- **The `as` name is deleted when the `except` block ends:** each clause can reuse `e`, but reading it after the block raises `NameError`. Assign it to another name to keep it.

## 185: Hello, `raise`

`raise` throws an exception: `raise TypeError("reason")`.

1. Raise an `Exception` with the message "A general exception has been raised", catch it right away, and print it.
2. Raise a `TypeError` with the message "It was the wrong type", catch it as `Exception`, and print it with the name of its real type:

```
1. Exception caught: A general exception has been raised
2. Exception caught: It was the wrong type (TypeError)
```

| HINT: |
| :---- |
| `type(e)` gives the class of the caught exception, and `.__name__` its name. |

### Solution

- **`except Exception` catches every subclass:** that's why the `TypeError` is caught, and why real code catches the most specific type it can handle. Ruff flags the broad form as BLE001. It doesn't catch `KeyboardInterrupt` or `SystemExit`, which derive from `BaseException` so that a broad `except Exception` doesn't block Ctrl+C or `sys.exit()`.
- **`str(e)` is only the message:** `repr(e)` shows the type too, as in `TypeError('It was the wrong type')`, and `e.args` holds the arguments passed to the exception.
- **Inside an `except` block, `raise ... from e` chains exceptions:** the new exception keeps the original as `__cause__`, and the traceback shows both.

## 186: Hello, custom exceptions

A custom exception is a class that inherits from `Exception`. By convention, its name ends in *Error*.

Write `MyCustomError`, raise it with a message, and catch it as `Exception`:

```
Expected: MyCustomError('Raised for illustration purposes')
```

### Solution

- **Inherit from `Exception`, not `BaseException`:** `BaseException` is reserved for exceptions such as `KeyboardInterrupt` and `SystemExit`, which a broad `except Exception` should let through.
- **A docstring is a complete class body:** the class needs no `pass` and no `__init__`. `Exception` already stores the message in `args` and shows it in `str()` and `repr()`.

## 187: Catching several exceptions in one `except`

One `except` clause can catch several exception types: `except (AttributeError, ValueError) as e:`.

Write `process_task(text)`, which splits a string such as `"Do homework,1"` into a title and an urgency, converts the urgency to an `int`, and then (on purpose) sets both as attributes of a string, which fails. Catch `AttributeError` and `ValueError` in a single clause, and call it with a numeric urgency and with a non-numeric one:

```
Error found: AttributeError("'str' object attribute 'title' is read-only")
Error found: ValueError("invalid literal for int() with base 10: 'a'")
```

### Solution

- **An exception that matches no clause escapes the `try`:** catching `NameError` instead of `ValueError` let the `ValueError` from `int("a")` end the program. Only list the types the code in the `try` can actually raise.
- **Since 3.14, the parentheses are optional without `as`:** `except AttributeError, ValueError:` works, but `except AttributeError, ValueError as e:` is a `SyntaxError: multiple exception types must be parenthesized when using 'as'`.

## 188: Custom messages in built-in exceptions

Built-in exceptions accept your own message: `raise ValueError("...")`.

Write a `Task` `NamedTuple` with a `title: str` and an `urgency: int`, and a function `process_task_str(text)` that parses a string such as `"Do homework,1"` into a `Task`. If the urgency isn't a number, raise a `ValueError` with the message `f"Incorrect value for urgency: {urgency_str!r}"`.

Call it with `"Laundry,#3"`, catch the error, and print `f"{e}"`, `e`, `type(e)` and `type(e).__name__`:

```
Incorrect value for urgency: '#3'
Incorrect value for urgency: '#3'
<class 'ValueError'>
ValueError
```

### Solution

- **Raise the new error `from` the original:** inside an `except` block, `raise ValueError(msg) from e` keeps the original exception as `e.__cause__`, and the traceback shows both, joined by "The above exception was the direct cause of the following exception". `raise ... from None` hides the original when it adds nothing.
- **`!r` in a message shows the value exactly:** `'#3'` is printed with quotes, so empty strings and stray spaces are visible.

### 189: exceptions hierarchy and reusing existing exception classes

The following diagram details the most common exceptions in Python:

![Exception hierarchy](../99_diagrams/exceptions-hierarchy.svg)

As a rule of thumb, you shouldn't inherit from `BaseException` to avoid catching system-exiting exceptions such as `SystemExit` or `KeyboardInterrupt`.

Instead, when creating your custom exceptions, you should inherit from `Exception`.

It is also recommended to use the existing class hierarchy instead of creating your own custom classes, as the former will be familiar to Python developers. If necessary, you can supply your own custom message for clarity.

Create a simple `Task` class that can be initialized with a title argument. Within the initializer, check that the type of the argument is a string, and if it's not, raise a `TypeError` exception with a custom message `"Please instantiate Task providing a string as its title"`.

Then in the main program, try to instantiate a `Task` with a title of a different type and in the except block print the exception to confirm the error can be clearly identified.

## 190: Custom exception hierarchy

Start a custom exception hierarchy with a base class that adds nothing, so callers can catch every error from your program with one `except`:

```python
class MyCustomError(Exception):
    """Base class for the errors in this program."""
```

Then add the behaviour (an initializer, a `__str__` method, and so on) in its subclasses.

Create `MyCustomError` and a subclass, `MyFileExtensionError`, whose initializer receives a `file_path`, calls the initializer of the superclass, and stores the path in an attribute. Give it a `__str__` method that returns `f"The file {self.file_path!r} is not a valid CSV file"`.

In `main()`, raise a `MyFileExtensionError` for `"log.txt"` inside a `try` block, and print the caught exception and its type:

```
The file 'log.txt' is not a valid CSV file (type: MyFileExtensionError)
```

### Solution

- **`super()` alone does nothing:** it only returns a proxy object. Call the method on it with `super().__init__(...)`.
- **Pass the initializer's own arguments to `super().__init__()`:** `Exception` stores them in `e.args`. `repr()` shows them, and `pickle` and `copy` call `MyFileExtensionError(*e.args)` to rebuild the error. With `__str__` building the message, `args` must be `(file_path,)`, not the message.

## 191: More on operator overloading

Besides the arithmetic methods from [Exercise 104](#104-operator-overloading), you can overload the comparison operators:

| Method | Operator |
| :----- | :------- |
| `__eq__()` / `__ne__()` | `==` / `!=` |
| `__lt__()` / `__le__()` | `<` / `<=` |
| `__gt__()` / `__ge__()` | `>` / `>=` |

Others include `__add__()` (`+`), `__sub__()` (`-`), `__truediv__()` (`/`), `__floordiv__()` (`//`), `__mod__()` (`%`), `__and__()` (`&`), `__or__()` (`|`), `__xor__()` (`^`), `__lshift__()` (`<<`) and `__rshift__()` (`>>`).

Create an `Amount` class built from an amount and a currency, and implement `__gt__()` so you can compare two amounts with `>`. Keep it naive: two amounts can be compared only when they share a currency, so otherwise raise a `ValueError` whose message names both currencies. In `main()`, compare amounts with the same and with different currencies, an amount with a `float`, and try `<` too:

```
Expected exception caught: TypeError("'>' not supported between instances of 'Amount' and 'float'")
Expected exception caught: ValueError("Can't compare € to $")
amount1 > amount2 = False
amount2 < amount1 = True
```

| HINT: |
| :---- |
| When the other operand isn't an `Amount`, return `NotImplemented` rather than raising: Python then tries the reflected method on the other operand, and raises the `TypeError` itself if neither works. |

### Solution

- **`<` works without `__lt__()`:** for `a < b`, Python first tries `a.__lt__(b)`. When that returns `NotImplemented`, it tries the reflected `b.__gt__(a)`. `>=` and `<=` still fail, because there's no `__ge__()` or `__le__()` to fall back on.
- **Without `__eq__()`, `==` compares identity:** `Amount(1, "€") == Amount(1, "€")` is `False`. `@functools.total_ordering` fills in the missing comparisons from `__eq__()` and one ordering method.

## 192: Built-in functions for collections

Python has built-in functions that work on any collection:

+ `sum()`: the sum of the elements.
+ `min()` / `max()`: the smallest and the largest element.
+ `sorted()`: a new, sorted list. The original is left untouched.
+ `reversed()`: an iterator over the elements in reverse order. The original is left untouched.

Create a list of 10 random integers, print it, and print the result of each function. After `sorted()` and `reversed()`, print the list again to show it hasn't changed:

```
nums = [6, 4, 13, 16, 1, 1, 14, 9, 19, 20]
sum(nums) = 103
min(nums) = 1
max(nums) = 20
sorted(nums) = [1, 1, 4, 6, 9, 13, 14, 16, 19, 20]
nums = [6, 4, 13, 16, 1, 1, 14, 9, 19, 20]
list(reversed(nums)) = [20, 19, 9, 14, 1, 1, 16, 13, 4, 6]
nums = [6, 4, 13, 16, 1, 1, 14, 9, 19, 20]
```

| HINT: |
| :---- |
| `reversed()` is lazy: wrap it in `list()` to see its elements. |

### Solution

- **`sorted()` always returns a list,** whatever you pass it: `sorted("cba")` is `['a', 'b', 'c']`. Compare it with `list.sort()` and `list.reverse()`, which change the list in place and return `None`.
- **`reversed()` needs a sequence,** something with a length and an index, such as a list, a tuple or a string. A `set` or a generator raises `TypeError: ... object is not reversible`.
- **`min()` and `max()` raise `ValueError` on an empty collection.** Pass `default=` to get a value instead.

## 193: Hello, command-line arguments

`sys.argv` is the list of command-line arguments a program receives. Its first element is the script itself.

Write a program that expects exactly three arguments. If it gets a different number, exit with a usage message. Otherwise, print each argument with its position:

```
$ python 193_cli_args.py foo "bar baz" 3
1 : foo
2 : bar baz
3 : 3

$ python 193_cli_args.py foo
Usage: python 193_cli_args.py ARG1 ARG2 ARG3
```

| HINT: |
| :---- |
| `sys.exit("message")` prints the message to standard error and exits with status 1. |

### Solution

- **Don't validate input with `assert`:** `python -O` removes assertions, so the check silently disappears. A failed `assert` also shows the user a traceback instead of a usage message.
- **Every argument is a `str`:** `3` arrives as `'3'`. The shell splits arguments on spaces unless you quote them, as in `"bar baz"`.

## 194: Command-line tools with `argparse`

The `argparse` module parses command-line options, checks them, and writes the usage and help messages for you.

Write a script that prints a greeting, with these options:

+ `-n`/`--name`: required, the name of the person to greet.
+ `-t`/`--type`: optional, the type of greeting: `formal`, `informal` or `friendly`. It defaults to `friendly`.
+ `-h`/`--help`: shows the description `"This script returns a greeting"`.

```
$ python 194_cli_argparse.py -n Ana
Heeey, Ana!!!

$ python 194_cli_argparse.py --name Ana -t formal
How do you do, Ana?

$ python 194_cli_argparse.py -n Ana -t rude
usage: 194_cli_argparse.py [-h] -n NAME [-t {formal,informal,friendly}]
194_cli_argparse.py: error: argument -t/--type: invalid choice: 'rude' (choose from 'formal', 'informal', 'friendly')
```

| HINT: |
| :---- |
| Look at the `required`, `choices` and `default` parameters of `add_argument()`. |

### Solution

- **`choices=` does the validation:** `argparse` rejects any other value with exit status 2 before your code runs, so you don't need to check it yourself.
- **`argparse` names the attribute after the long option:** `--name` becomes `args.name`, so you rarely need `dest=`. Use `metavar=` to change only the placeholder in the help.
- **`prog` defaults to the script's name,** so leave it out unless you need a different one.

## 195: Hello, `re` module

The `re` module provides regular expressions. You can use it in two ways:

+ **Compile a pattern first:** `re.compile()` returns a `Pattern` object, whose methods (`search()`, `findall()`, `split()`, and so on) take only the string.
+ **Call the module-level functions:** `re.search()`, `re.findall()` and the rest take the pattern and the string in one call.

Write a program that compiles the pattern `"do"`, prints it with its type, and calls its `search()` method on `"do homework"` and on a string with no match, and its `findall()` method on `"don't do that"`. Then do the same searches with the module-level functions:

```
pattern = re.compile('do') (Pattern)
match = <re.Match object; span=(0, 2), match='do'> (Match)
No matches found
matches = ['do', 'do'] (list)
-----------------------------------
match = <re.Match object; span=(0, 2), match='do'> (Match)
No matches found
matches = ['do', 'do'] (list)
```

| HINT: |
| :---- |
| Use `type(obj).__name__` to print the name of a type. |

### Solution

- **Both ways compile the pattern:** the module-level functions keep a cache of the patterns they compile, so speed rarely decides between them. Compile a pattern when you reuse it, or to give it a name.
- **`search()` returns `None` when nothing matches,** not an empty `Match`. Check it before you use it: `if match := pattern.search(text):`.
- **A pattern matches inside words:** `findall()` finds the `do` in `don't` too.

## 196: Splitting messy data with regex

`str.split()` takes a single separator. When a string mixes several of them, split it with a regular expression instead.

Split `"field1,field2;field3;field4_field5"` into its fields with the `split()` method of a compiled pattern, and print them:

```
fields = ['field1', 'field2', 'field3', 'field4', 'field5']
```

| HINT: |
| :---- |
| Write the pattern as a raw string, `r"..."`, and use `\|` for "or". |

### Solution

- **A character class is simpler for single characters:** `r"[,;_]"` matches any one of them, like `r",|;|_"`. Character classes come in a later exercise.
- **Repeated separators leave empty fields:** `"a,,b"` splits into `['a', '', 'b']`. Add `+` to treat a run of separators as one, as in `r"[,;_]+"`.

## 197: Raw strings for regex patterns

A backslash is an escape character twice over: first for Python, in string literals (`"\t"` is a tab), and then for the regex engine (`\d` is a digit, `\t` is a tab, and `\\` is a literal backslash). A raw string, `r"..."`, removes only the first layer: Python passes every backslash on to the regex engine as it is.

Search for the literal text `\task` (a backslash followed by `task`) in `r"some text that contains \task in it"`, and work out which pattern finds it:

| Pattern | What the regex engine receives | Matches `\task`? |
| :------ | :----------------------------- | :--------------- |
| `r"\task"` | `\task`: a tab, then `ask` | No |
| `r"\\task"` | `\\task`: a backslash, then `task` | Yes |
| `"\\\\task"` | `\\task`: the same, without a raw string | Yes |

| HINT: |
| :---- |
| `re.escape(text)` adds the backslashes for you when you search for literal text. |

### Solution

- **A raw string doesn't make the regex engine stop interpreting backslashes:** it only stops Python from interpreting them first. To match one literal backslash, the regex still needs `\\`. With a raw string you write two backslashes; without one you'd write four.
- **`repr()` shows backslashes doubled:** `print(f"{TEXT = }")` shows `'...\\task...'`, but the string contains a single backslash, as `print(TEXT)` shows.

## 198: Regex boundary anchors

The anchors `^` and `$` match a position, not a character: the start and the end of the string.

| Pattern | Matches |
| :------ | :------ |
| `^foo` | `foo` at the start of the string |
| `bar$` | `bar` at the end of the string |
| `^foo bar$` | exactly `foo bar`, and nothing else |

Use `re.search()` with each of these patterns and strings, and print whether it matches:

| Pattern | String | Match? |
| :------ | :----- | :----- |
| `"^hi"` | `"hi, Python!"` | Yes |
| `"task$"` | `"do the task"` | Yes |
| `"^hi task$"` | `"hi task"` | Yes |
| `"^hi task$"` | `"hi Python task"` | No |

| HINT: |
| :---- |
| Write a small function that searches for a pattern and prints the pattern, the string and the result, and call it once for each row. |

### Solution

- **`re.fullmatch()` does what `^...$` does:** it matches only when the whole string matches. `re.match()` anchors only the start.
- **`$` also matches before a final newline:** `re.search("task$", "do the task\n")` finds a match. Use `re.fullmatch()` or `\Z` when a trailing newline must not count.
- **With `re.MULTILINE`, `^` and `$` match at the start and end of each line,** not only of the whole string.

## 199: Regex quantifiers

A quantifier says how many times the item before it may repeat:

| Pattern | Matches `h` followed by |
| :------ | :---------------------- |
| `hi?` | zero or one `i` |
| `hi*` | zero or more `i` |
| `hi+` | one or more `i` |
| `hi{3}` | exactly three `i` |
| `hi{2,3}` | two or three `i` |
| `hi{2,}` | two or more `i` |

Quantifiers are *greedy*: they match as many repetitions as they can. A `?` after a quantifier makes it *lazy*, so it matches as few as it can: `hi+?` matches `h` followed by a single `i`.

Use `re.findall()` to check what each of these patterns finds in `"h hi hii hiii hiiii"`: `hi?`, `hi*`, `hi+`, `hi{3}`, `hi{2,3}`, `hi{2,}`, `hi??`, `hi*?`, `hi+?` and `hi{2,}?`. Then print a report with a loop, with the arrows aligned:

```
'hi?'     ==> ['h', 'hi', 'hi', 'hi', 'hi']
'hi*'     ==> ['h', 'hi', 'hii', 'hiii', 'hiiii']
'hi+'     ==> ['hi', 'hii', 'hiii', 'hiiii']
...
'hi{2,}?' ==> ['hii', 'hii', 'hii']
```

| HINT: |
| :---- |
| A format specifier can contain a nested replacement field, as in `f"{text:{width}}"`. |

### Solution

- **`max(items, key=len)` returns the longest item, not its length:** `key=` only decides how to compare. Use `max(len(item) for item in items)` for the width.
- **A lazy quantifier still has to reach its minimum:** `hi??` and `hi*?` match only `h`, but `hi{2,}?` still matches `hii`.

## 200: Regex character classes and sets

A character class matches one character of a given kind, and a set, written in brackets, matches one character from a list you choose:

| Pattern | Matches one |
| :------ | :---------- |
| `\d` / `\D` | digit / character that isn't a digit |
| `\s` / `\S` | whitespace character (space, `\t`, `\n`, `\r`, `\f`, `\v`) / character that isn't whitespace |
| `\w` / `\W` | word character (letter, digit or underscore) / character that isn't one |
| `.` | character other than a newline |
| `[abc]` | of `a`, `b` or `c` |
| `[a-z]` | character in the range `a` to `z` |
| `[^abc]` | character that isn't `a`, `b` or `c` |

Use `re.findall()` to check what each of these patterns finds in `"#1$wm_ M\t"`: `\d`, `\D`, `\s`, `\S`, `\w`, `\W`, `.`, `[lmn]` and `[wm]`. Then print a report with a loop, with the arrows aligned:

```
\d    ==> ['1']
\D    ==> ['#', '$', 'w', 'm', '_', ' ', 'M', '\t']
...
[wm]  ==> ['w', 'm']
```

| HINT: |
| :---- |
| Print the patterns without `!r`: `repr()` would show each backslash doubled. |

### Solution

- **`[wm]` is one character, not the sequence `wm`:** it finds `w` and `m` separately.
- **`\d` and `\w` match Unicode, not just ASCII:** `\w` matches the `é` in `café`, and `\d` matches the Arabic-Indic digit `٣`. Pass `re.ASCII` to limit them to ASCII.
- **`.` skips newlines unless you pass `re.DOTALL`.**
- **`\b` isn't a character class:** like `^` and `$`, it matches a position, the edge of a word. `r"\bhi\b"` finds `hi`, but not the `hi` inside `this`.

## 201: Regex alternation, groups and negated sets

| Pattern | Matches |
| :------ | :------ |
| `a\|b` | `a` or `b` |
| `(abc)` | `abc`, captured as a group |
| `[^a]` | one character other than `a` |

Use `re.findall()` to check what each pattern finds:

```
re.findall('a|b', 'a c d d b ab') = ['a', 'b', 'a', 'b']
re.findall('a|b', 'c d d b') = ['b']
re.findall('(abc)', 'ab bc abc ac') = ['abc']
re.findall('[^a]', 'abcde') = ['b', 'c', 'd', 'e']
```

| HINT: |
| :---- |
| Write a helper that runs `findall()`, asserts the expected result and prints it, so each case is one call. |

### Solution

- **`|` has the lowest precedence:** `gre|ay` means `gre` or `ay`, not `gr`, then `e` or `a`, then `y`. Use parentheses to limit it: `gr(e|a)y`.
- **Groups change what `findall()` returns:** it returns the groups' contents, not the whole match. `re.findall("gr(e|a)y", "grey gray")` is `['e', 'a']`. A non-capturing group, `(?:...)`, groups without capturing, so `gr(?:e|a)y` returns `['grey', 'gray']`.

## 202: Regex `Match` objects

`re.search()` and `re.match()` return a `Match` object when they find the pattern, and `None` when they don't. `re.match()` only looks at the start of the string. A `Match` object gives you the matched text and its position, both for the whole match (group 0) and for each group in parentheses (groups 1, 2, ...):

| Method | Returns |
| :----- | :------ |
| `groups()` | a tuple with the text of groups 1, 2, ... |
| `group(n)` | the text of group `n`; `group()` is `group(0)`, the whole match |
| `span(n)` | a `(start, end)` tuple for group `n`; `span()` is `span(0)` |
| `start(n)` / `end(n)` | the two halves of `span(n)` |

Write a function that searches for a pattern and prints all of the above for the whole match and for each group, or says there's no match. Use it on:

1. `r"(\w\d+)"` (a word character followed by one or more digits) in `"xyza2b1c3dd"`.
2. A pattern that captures the task name and the priority in `"Homework, urgent; today"` as two groups.

Try to predict each result before you run it:

```
match.groups() = ('Homework', 'urgent')
match.group(0) = 'Homework, urgent; today'; match.span(0) = (0, 23); match.start(0) = 0; match.end(0) = 23
match.group(1) = 'Homework'; match.span(1) = (0, 8); match.start(1) = 0; match.end(1) = 8
match.group(2) = 'urgent'; match.span(2) = (10, 16); match.start(2) = 10; match.end(2) = 16
```

### Solution

- **`end()` is one past the last character,** like the stop of a slice: `text[match.start(n):match.end(n)]` is `match.group(n)`.
- **`span()` returns a plain tuple:** `start()` and `end()` are methods of the `Match` object, not of the span.
- **`search()` returns the first match only:** in `"xyza2b1c3dd"` it stops at `a2`. Use `findall()` or `finditer()` to get every match.

## 203: Finding a match anywhere with `re.search()`

`re.search()` scans the string from the start and returns a `Match` for the first place the pattern matches, or `None` if it matches nowhere.

Search for one or more consecutive digits, `r"\d+"`, in `"ab12xy34st4ou"` and in `"abxy"`, and print the result. Try to predict it first:

```
match.group(0) = '12'; match.span(0) = (2, 4); match.start(0) = 2; match.end(0) = 4
-----------------------------------
No matches found
```

| HINT: |
| :---- |
| Reuse the printing function from exercise 202. |

### Solution

- **`search()` stops at the first match:** it finds `12`, not `34` or `4`. Use `findall()` or `finditer()` to get every match.
- **`+` is greedy:** it takes both digits, `12`, not just `1`.

## 204: Matching at the start with `re.prefixmatch()`

`re.prefixmatch()` returns a `Match` only when the pattern matches at the very start of the string. It's the clearer name, new in Python 3.15, for `re.match()`, which does the same.

Use it to look for one or more consecutive digits, `r"\d+"`, in `"ab12xy"` and in `"12ab24xy36"`, and print the result. Try to predict it first:

```
No matches found
-----------------------------------
match.group(0) = '12'; match.span(0) = (0, 2); match.start(0) = 0; match.end(0) = 2
```

### Solution

- **`prefixmatch()` only tries position 0:** it finds nothing in `"ab12xy"`, even though the string contains digits. In `"12ab24xy36"` it never looks at `24` or `36`.
- **Three ways to anchor a match:** `re.search()` matches anywhere, `re.prefixmatch()` matches at the start (like `^` in `re.search()`), and `re.fullmatch()` matches the whole string. `re.fullmatch(r"\d+", "12ab")` is `None`.

## 205: Finding every match with `re.findall()`

`re.findall()` returns a list with every match in the string. What each item is depends on the groups in the pattern:

| Groups in the pattern | Each item is |
| :-------------------- | :----------- |
| none | the whole match, a `str` |
| one | the text of that group, a `str` |
| two or more | a tuple with the text of each group |

Use `re.findall()` for each of these, and print the result:

1. In `"hi hey hello"`, an `h`, then `i` or `e`, then any word character. Don't use groups.
2. In `"Hey hello"`, `h` or `H` as one group, then `i` or `e` as a second group.
3. In `"hi Hey hello"`, `h` or `H` as a group.

```
matches = ['hey', 'hel']
matches = [('H', 'e'), ('h', 'e')]
matches = ['h', 'H', 'h']
```

### Solution

- **With groups, `findall()` drops the rest of the match:** in case 3, you get only the `h` or `H`, not `hi` or `Hey`. Use a non-capturing group, `(?:...)`, when you need parentheses but want the whole match, or `finditer()` when you need both.
- **`hi` isn't found in case 1** because `\w` needs one more word character after the `i`, and a space follows.
- **`re.IGNORECASE`** is the usual alternative to spelling out `h|H` or `[hH]`.

## 206: Iterating over matches with `re.finditer()`

`re.finditer()` returns an iterator that yields a `Match` object for each match, so, unlike `findall()`, you get both the whole match and its groups, with their positions.

In `"hi Hey Hello"`, match `h` or `H` as one group, followed by `i` or `e` as a second group. Go over the matches in three ways:

1. Call `next()` on the iterator until it raises `StopIteration`.
2. Turn the iterator into a list with `list()`, and loop over the list.
3. Loop over the iterator directly with `for`.

Each way should find the same three matches:

```
'hi' ('h', 'i') (0, 2)
'He' ('H', 'e') (3, 5)
'He' ('H', 'e') (7, 9)
```

### Solution

- **An iterator can be used only once:** after a loop or `list()` has exhausted it, it yields nothing. Call `re.finditer()` again for each pass, as here.
- **`for` handles `StopIteration` for you:** it's what the `next()` loop in step 1 does by hand. `StopIteration` carries no message, so printing it shows an empty string.
- **`finditer()` never yields `None`,** so a function that receives its matches doesn't need an `if match:` check.

## 207: Splitting with `re.split()`

`re.split()` splits a string wherever the pattern matches.

Split `"a1b2c3d4e"` on every run of one or more digits, and print the parts:

```
result_parts = ['a', 'b', 'c', 'd', 'e']
```

### Solution

- **A group in the pattern keeps the separators:** `re.split(r"(\d+)", "a1b22c")` is `['a', '1', 'b', '22', 'c']`.
- **A separator at either end leaves an empty string:** `re.split(r"\d+", "1a2")` is `['', 'a', '']`.
- **Pass `maxsplit` by keyword:** `re.split(r"\d+", text, maxsplit=1)`. Passing it by position is deprecated.

## 208: Replacing with `re.sub()`

`re.sub()` returns a copy of the string with every match of the pattern replaced.

Replace every character of `"123,456_789"` that isn't a digit with `"-"`:

```
result = '123-456-789'
```

### Solution

- **The replacement can refer to groups:** `\1`, `\2`, ... insert the text of each group, so `re.sub(r"(\d+)-(\d+)", r"\2-\1", "12-34")` is `'34-12'`. Write the replacement as a raw string too.
- **The replacement can be a function:** it receives each `Match` and returns the replacement text. `re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "a1 b20")` is `'a2 b40'`.
- **`re.subn()` also returns the number of replacements:** `('123-456-789', 2)`.

## 209: Extracting delimited data from one line

Extract the fields from `"fld1_,fld2__,fld3,,__fld4_,_fld5"` so that you get `["fld1", "fld2", "fld3", "fld4", "fld5"]`. Do it in two ways: by splitting on the separators with `re.split()`, and by matching the fields themselves with `re.findall()`.

```
Successfully split data using '_*,+_*': actual = ['fld1', 'fld2', 'fld3', 'fld4', 'fld5']
Successfully found data using '[a-z]+[0-9]+': actual = ['fld1', 'fld2', 'fld3', 'fld4', 'fld5']
```

### Solution

- **`split()` describes the separators, and `findall()` describes the data.** Matching the data is often sturdier: `_*,+_*` removes underscores only next to a comma, so a string that started with `_fld1` would keep its leading `_`.
- **Every part of a pattern needs its own quantifier:** `[a-z][0-9]` matches only `d1`, and `[a-z]+[0-9]` turns `fld10` into `fld1`.
- **Don't use `\w+` for the fields:** `\w` includes `_`, so it returns `'fld1_'` and `'__fld4_'`.

## 210: Extracting data from multiple lines

This text mixes valid task records, in the form `id, title; description`, with random lines, as you might find in a log after a crash:

```
101, Homework; Complete physics and math
some random nonsense
102, Laundry; Wash all the clothes today
54, random; record
103, Museum; All about Egypt
1234, random; record
Another random record
```

1. Write a pattern that matches the valid records and none of the others, and check it against both kinds of line.
2. Add groups to the pattern, and print a report of every line, with the fields of each valid record:

    ```
    Matched:  task_id='101', task_title='Homework', task_description='Complete physics and math'
    No Match: some random nonsense
    ```

3. Build a list of `Task` named tuples, with an `int` id, from the valid records, and print it.

### Solution

- **To check a whole line, use `re.fullmatch()`:** `re.prefixmatch()` accepts a line as soon as its start matches. With a description pattern of `\w+`, it accepted `101, Homework; Complete physics and math` while capturing only `Complete`.
- **Inside brackets, `+` and `*` are plain characters:** `[\w+ *]+` also accepts `a+*b`. A set of word characters and spaces is `[\w ]+`.
- **With `re.MULTILINE`, you don't need to split the text:** `^` and `$` match at every line, so `re.finditer(r"^(\d+), (\w+); (.+)$", DATA, re.MULTILINE)` yields one `Match` per valid record.

## 211: Regex named groups

`(?P<name>pattern)` gives a group a name, so you can read it with `match.group("name")` instead of by its number. `r"(\d+)"` becomes `r"(?P<number>\d+)"`.

Take the records from exercise 210, in which a title can now have several words:

```
101, Homework; Complete physics and math
some random nonsense
102, Laundry; Wash all the clothes today
54, random; record
103, Museum Visit; All about Egypt
1234, random; record
Another random record
```

1. Write a pattern with named groups for the task id, title and description, and print a report of every line:

    ```
    Matched:  101, Homework, Complete physics and math
    No Match: some random nonsense
    ```

2. Build a list of `Task` named tuples from the valid records, and a list of the invalid lines, and print both.

### Solution

- **`match["name"]` is short for `match.group("name")`,** and numbered groups still work: `match[1]`.
- **Named groups make the pattern document itself:** split over several raw strings, as here, each line names the field it matches.

## 212: Regex named groups as a dict with `groupdict()`

`match.groupdict()` returns every named group in a dict, with the group names as keys. Use it when the fields move on together, for example to build an object, rather than reading them one by one with `match["name"]`.

Using the records from exercise 211:

1. Print the same report as in 211, reading the fields from `groupdict()`.
2. Name the groups after the fields of `Task`, and build each `Task` by unpacking the dict with `**`.

```
Task(id_=101, title='Homework', description='Complete physics and math')
No Match: some random nonsense
...
```

### Solution

- **Every group comes back as a `str`,** and a `NamedTuple` doesn't convert types: `Task(**match.groupdict())` with `id_: int` silently stores `'101'`. Convert the id first, by merging the dict with the converted value: `match.groupdict() | {"id_": int(match["id_"])}`.
- **Use `[]`, not `.get()`, on the dict:** every named group is always a key (`None` if the group didn't take part in the match), so `.get()` only hides typos in the key, returning `None` instead of raising `KeyError`.
- **`groupdict(default="")`** replaces the `None` of every group that didn't take part in the match.
- **A type checker can't verify `**` unpacking of a dict:** a `dict` has a single value type for all its keys, so Pyrefly can't know that `"id_"` now holds an `int`. In typed code, pass the fields as keyword arguments, `Task(id_=int(match["id_"]), title=match["title"], ...)`, or wrap that in a class method such as `Task.from_match()`.
