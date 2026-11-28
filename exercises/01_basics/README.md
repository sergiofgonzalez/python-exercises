# Misc Python Exercises: 01 - The Basics
> a project with assorted basic Python exercises of different nature and complexity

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