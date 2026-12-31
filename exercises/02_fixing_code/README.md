# Misc Python Exercises: 02 - Fixing Python Code
> A project with assorted programs that need some fixing, taken from [pylings](https://github.com/thesayfulla/pylings).


The programs are checked with pytest. In order to run them, you need to do:

```sh
uv run pytest <exercise>
```

If you need to debug, make sure your Python interpreter is set to the venv found within `exercises/02_fixing_code/.venv/bin/python`.

## 001: Numbers

Warm-up numbers1: integer division, modulo, float comparison

Fix the three functions so the tests pass. Also, rewrite the test using pytest and add type hints when necessary.

## 002: Strings

Warm-up strings1: split, join, slicing, rpartition

Fix the three functions so the tests pass. Also, rewrite the test using pytest and add type hints when necessary.

## 003: Strings 2

Warm-up strings2: f-string formatting

Fix the three functions so the tests pass. Also, rewrite the test using pytest and add type hints when necessary.

## 004: Truthiness

Warm-up truthiness1: truthy / falsy values and None

Fix the three functions so the tests pass. Careful: `0`, `''` and `[]` are all falsy, but they are not `None`. Also, rewrite the test using pytest and add type hints when necessary.

## 005: Comprehensions

Warm-up comprehensions1: list, dict and nested comprehensions

Implement the five functions so the tests pass, each as a single comprehension or generator expression. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`flatten_matrix()`**: the classic nested comprehension `[item for row in matrix for item in row]` reads its `for` clauses in the same order as nested loops. Python 3.15 also allows unpacking in comprehensions (PEP 798), so `[*row for row in matrix]` does the same. Pyrefly doesn't support this syntax yet, hence the `# pyrefly: ignore`.
- **`total_size()`**: `sum(size for _, size in files)` passes a generator expression straight to `sum()`, with no extra parentheses and no intermediate list. Wrapping it in `[...]` builds a throwaway list first.
- **`transpose()`**: `zip(*matrix)` unpacks the rows as separate arguments, so `zip` yields the columns as tuples, and `list(...)` turns each one back into a list. `strict=True` raises a `ValueError` on ragged rows instead of silently dropping values.

## 006: Dicts

Warm-up dicts1: `dict.get`, `setdefault`, merging

Fix the functions so the tests pass. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`count_words()`**: `counts[word] = counts.get(word, 0) + 1` gives missing keys a default of `0` instead of raising a `KeyError`.
- **`group_by_length()`**: `defaultdict(list)` is the idiomatic way to group: `groups[len(word)].append(word)` creates the empty list the first time a key is used. On a plain dict, `groups.setdefault(len(word), []).append(word)` does the same, since `setdefault` stores the default and returns the stored list. `groups.get(key, [])` also works, but you have to assign the list back, because `.append()` returns `None`.
- **`invert()`**: swap key and value in the comprehension: `{v: k for k, v in d.items()}`.
- **`merge_settings()`**: `dict.update()` mutates `defaults`, so copy first (`result = defaults.copy()`) or build a new dict with `defaults | overrides` (Python 3.9+). Python 3.15 also allows `{**d for d in [defaults, overrides]}` (PEP 798). In every form, later dicts win.

## 007: Dicts 2

Warm-up dicts2: `Counter` and `defaultdict`

Implement both functions using `collections.Counter` and `collections.defaultdict`. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`top_n_words()`**: three versions, from imperative to idiomatic:
  - **v0**: `defaultdict(int)` counts by hand, since calling `int()` with no arguments returns `0` for an unseen word. Note that `defaultdict` calls its factory with no arguments, so `defaultdict(lambda x: 0)` raises a `TypeError`. Use `defaultdict(lambda: 0)` instead. Ties work because dicts keep insertion order and `sorted()` is stable, so equal counts stay in first-seen order. Slice with `[:n]` instead of indexing over `range(n)`, which raises an `IndexError` when `n` exceeds the number of distinct words.
  - **v1**: `Counter(...)` does the counting, and `.most_common(n)` sorts and truncates. It also orders ties by first appearance.
  - **v2**: lowercase the whole text once with `text.lower().split()`, instead of building a list to lowercase each word.
- **`index_by_first_letter()`**: `defaultdict(list)` creates the empty list the first time a letter appears. Wrap the result in `dict(...)` to return a plain dict, since the test checks `type(result) is dict`.

## 008: Lists

Warm-up lists1: aliasing, shallow and deep copies

Fix the functions so they never change the caller's data by accident. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`add_default_tags()`**: `result = tags` doesn't copy the list. It binds a second name to the same list, so `.append()` changes the caller's list. Build a new list with `[*tags, "new"]` instead.
- **`make_board()`**: `[["."] * n] * n` repeats `n` references to the **same** row list, so changing one cell changes the whole column. Build each row separately: `[["."] * n for _ in range(n)]`. The inner `["."] * n` is safe because strings are immutable.
- **`copy_grid()`**: `grid.copy()` is shallow: it creates a new outer list, but the inner lists are still shared. `deepcopy()` copies them too.

## 009: Lists 2

Warm-up lists2: mutating while iterating, order-preserving dedupe

Fix both functions. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`remove_negatives()`**: removing items from a list while looping over it skips elements, because everything after the removed item shifts one position left. Two ways around it:
  - **v1**: loop backwards with `reversed(range(len(nums)))` and `del nums[i]`. Deleting only shifts the items you've already visited.
  - **v2**: `nums[:] = [n for n in nums if n >= 0]` is the idiomatic option. Slice assignment replaces the contents of the caller's list, while `nums = [...]` would only rebind the local name.
- **`dedupe_keep_order()`**: `list(set(items))` loses the order. `list(dict.fromkeys(items))` is the idiom: dict keys are unique, the first occurrence wins, and dicts keep insertion order.

## 010: Sets

Warm-up sets1: set operations

Implement the functions with set operations. `has_duplicates()` must be fast (O(n)). Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`common_friends()` / `only_in_first()`**: `set(a) & set(b)` (intersection) and `set(a) - set(b)` (difference) also remove duplicates. Sets have no order, so wrap the result in `sorted()`, which returns a list.
- **`has_duplicates()`**: `len(set(items)) < len(items)`. Building the set is O(n), while comparing every pair, or calling `items.count()` for each item, is O(n²).

## 011: Tuples

Warm-up tuples1: tuples and unpacking

Implement the functions using tuple unpacking. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`min_max()`**: `return min(nums), max(nums)` already returns a tuple. The comma creates the tuple, not the parentheses.
- **`head_tail()`**: `first, *rest = items`. The starred name always gets a list, which is empty if there's only one item. An empty input raises a `ValueError`, because `first` has nothing to bind to.
- **`swap_pairs()`**: unpack in the `for` clause, `[(b, a) for a, b in pairs]`, instead of indexing with `pair[1], pair[0]`.

## 012: `*args`, `**kwargs` and keyword-only parameters

Warm-up args1: `*args`, `**kwargs`, keyword-only parameters

Implement `total` and `make_url`, and make `timeout` keyword-only in `connect`. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`connect()`**: a bare `*` in the signature makes every parameter after it keyword-only: `def connect(host, port=5432, *, timeout=10)`.
- **`make_url()`**: building the query string by hand doesn't escape special characters, so `q="a b&c"` would break the URL. `urllib.parse.urlencode()` takes the `**query` dict directly and escapes the values:

  ```python
  query_str = f"?{urlencode(query)}" if query else ""
  ```

  `urlencode({"q": "a b&c"})` gives `'q=a+b%26c'`. For the path parts, `urllib.parse.quote()` does the same job.
- **`total()`**: `sum()` already returns `0` for no arguments, so `sum(nums)` covers both tests.
- **`str.join()` takes any iterable:** pass it a generator expression, without the brackets of a list comprehension.

## 013: Closures

Warm-up closures1: closures, late binding, `nonlocal`

Fix both functions so the tests pass. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

#### The problem: late binding

A **closure** is a function that uses a variable from an enclosing function's scope. It doesn't store the variable's *value*. It stores a reference to the *variable*, and looks up its current value each time it's called. This is called *late binding*.

```python
fs = [lambda x: i * x for i in range(4)]
[f(10) for f in fs]  # [30, 30, 30, 30], not [0, 10, 20, 30]
```

All four lambdas share the same `i`. By the time any of them is called, the loop has finished and `i == 3`. The same happens with a `def` inside a `for` loop. Ruff's `B023` rule flags it.

#### The fixes: capture the value at creation time

Every fix captures the **current** value of `i` when each function is created:

- **v0, `functools.partial`**: `partial(func, i=i)` stores the value of `i` inside the partial object straight away. `partial(operator.mul, i)` does the same without a lambda, and it's fully typed, while the lambda's parameters are untyped.
- **v1, factory function**: each call to `_make_mult(i)` creates a new scope with its own `i`, and the inner `f` closes over that scope. This is the cleanest fix, and the signature of `f` stays exactly `(x) -> float`.
- **v2 / v3, default argument**: `def f(x, i=i)` or `lambda x, i=i: ...`. Default values are evaluated once, when the `def` or `lambda` runs, so each function keeps the `i` of its own iteration. This is a common idiom, but `i` becomes part of the signature, and a caller can override it with `f(10, i=99)`.

Two typing notes:

- Lambdas can't be annotated. They get their types from the context, such as the declared return type of the enclosing function. If you need explicit types, use a `def`.
- In v2, `result = []` needs an annotation, `list[Callable[[float], float]]`. Otherwise pyrefly infers the element type from the first `.append()`, and because `list` is invariant, that more specific list type doesn't match the declared return type.

#### `make_counter()`: `nonlocal`

Reading an enclosing variable needs nothing special, but **assigning** to it does. Any assignment in a function body, including `count += 1`, makes the name local to that function at compile time. `count += 1` then reads a local `count` that has no value yet, and raises an `UnboundLocalError`. `nonlocal count` tells Python to rebind the enclosing function's variable. Each call to `make_counter()` creates a new `count`, so the counters are independent.

## 014: Defaults

Warm-up defaults1: mutable and time-dependent default arguments

Fix the default arguments so the tests pass. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`log_event()`**: default values are evaluated **once**, when the `def` statement runs, not on each call. With `when: float = time.time()`, `time.time()` runs a single time, at import, and every call that leaves out `when` gets that same timestamp. Use `None` as a sentinel and call the function in the body: `if when is None: when = time.time()`. The same rule explains the `add_item()` bug: a `[]` default is a single list shared by all calls.

## 015: Sorting

Warm-up sorting1: `sorted`, key functions, stability

Fix `by_age()` and implement the other two functions with `sorted(..., key=...)`. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`by_age()`**: `list.sort()` sorts in place and returns `None`, so the original both changed the caller's list and returned nothing. `sorted()` returns a new list. Sorting is *stable*, so people with the same age keep their original order.
- **`by_age_desc_then_name()`**: a tuple key, `(-age, name)`, sorts by several fields: tuples compare item by item, and negating a number reverses its order. `reverse=True` would also reverse the names. To sort a non-numeric field in descending order, use two stable sorts instead, secondary key first: `sorted(sorted(people, key=itemgetter(0)), key=itemgetter(1), reverse=True)`, with `operator.itemgetter`.
- **`top_scores()`**: iterating over a dict yields its keys, so `sorted(scores, key=lambda name: (-scores[name], name))` returns the names directly, without `.items()`. Slice with `[:n]`. `heapq.nsmallest(n, scores, key=...)` avoids sorting everything when `n` is much smaller than the dict.

## 016: Errors

Warm-up errors1: narrow `except`, closing files, `finally`

Fix the three functions so the tests pass. Read each docstring carefully. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`parse_age()`**: a bare `except:` catches every exception, including the `TypeError` from `int(None)`, so a bug in the caller is treated like bad input. It even catches `KeyboardInterrupt`. Catch only `ValueError`, which `int()` raises for text that isn't a whole number. For the range check, `not MIN_AGE <= age <= MAX_AGE` is a chained comparison. It means `not (MIN_AGE <= age and age <= MAX_AGE)`, evaluates `age` only once, and the named constants replace the magic numbers.
- **`read_first_line()`**: a file opened without `with` stays open until garbage collection closes it, which emits a `ResourceWarning`. `with Path(path).open(...) as f:` closes it on `return` and on exceptions.
- **`run_steps()`**: `try/finally` appends `"done"` whether the loop finishes or a step raises, and the exception still propagates. The type `Callable[[], object]` describes a step called with no arguments whose return value is ignored. `object` accepts any return type, including `boom()`'s `Never`.
- **`lazy from collections.abc import Callable`**: lazy imports (PEP 810, Python 3.15) load the module on first use. Ruff's `TC003` suggests one because `Callable` only appears in an annotation, and annotations are no longer evaluated at runtime.

## 017: Errors 2

Warm-up errors2: custom exceptions and `raise ... from`

Make `InsufficientFundsError` a useful exception, and chain `ConfigError` to the original error. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`InsufficientFundsError`**: build the message in `__init__` and pass it to `super().__init__()`. `Exception.__str__` formats `self.args`, which that call fills in, so `str(error)` and tracebacks show the message without a `__str__` override. Store the data as attributes as well (`self.balance`, `self.amount`), so callers can read it without parsing the message. If you skip `super().__init__()`, `args` holds only the positional arguments. Raising with keyword arguments then leaves it empty, and `str(error)` is `""`. Ruff's `N818` asks for the `Error` suffix, hence the rename from `InsufficientFunds`.
- **`load_config()`**: catch `json.JSONDecodeError`, not `Exception`, and re-raise with `raise ConfigError(msg) from e`. `from` sets `__cause__`, and the traceback shows both errors, linked by "The above exception was the direct cause of the following exception". Without `from`, Python still keeps the original error in `__context__`, but the traceback says "During handling of the above exception, another exception occurred", which reads like a bug in the handler. `raise ... from None` hides the original error.
- **Tests**: `with pytest.raises(...) as exc_info` gives you an `ExceptionInfo`. The exception itself is `exc_info.value`, which corresponds to unittest's `cm.exception`.

## 018: Classes

Warm-up classes1: `__init__`, attributes, `__repr__`

Fix `Point` and add a `__repr__`. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`__init__()`**: `x = x` only rebinds the local parameter. Attributes must be set on the instance: `self.x = x`.
- **`distance_to()`**: the y difference wasn't squared. `math.dist((self.x, self.y), (other.x, other.y))` avoids writing the formula by hand.
- **`__repr__()`**: `type(self).__name__` keeps the right name in subclasses, and `!r` formats each value with `repr()`, so strings keep their quotes. Containers use the `repr()` of their items, which is why `str([Point(1, 2)])` gives `[Point(x=1, y=2)]`. Without a `__str__`, `str()` also falls back to `__repr__`.
- **`other: Point`**: since Python 3.14, annotations are evaluated lazily (PEP 649), so a method can name its own class without quotes or `from __future__ import annotations`.

## 019: Classes 2

Warm-up classes2: class attributes vs instance attributes

Give each team its own members list, and make `Team.created` count every team created. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`members`**: a mutable value assigned in the class body is created once and shared by every instance, so `a.add("ann")` also changed `b.members`. Create the list in `__init__` (`self.members = []`) so each team gets its own. The class-level `members: list[str]`, with no value, only declares the attribute's type.
- **`created`**: `self.created += 1` reads the class value, then writes a new instance attribute that hides it, so `Team.created` stayed at `0`. Increment it through the class: `Team.created += 1`. Annotate it with `ClassVar[int]` to mark it as a class attribute.
- **Tests**: `@pytest.fixture(autouse=True)` runs before every test in the module, like unittest's `setUp`, so the tests don't need to request it.

## 020: Dataclasses

Warm-up dataclasses1: `default_factory`, `frozen`

Give each `Order` its own items list, and make `Money` immutable and usable as a dict key. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`Order`, `field(default_factory=...)`**: as with the `[]` default in 014 and the class-level list in 019, a mutable default would be one list shared by every order. `@dataclass` refuses it at class creation: `ValueError: mutable default <class 'list'> for field items is not allowed: use default_factory`. `default_factory` takes a callable that `@dataclass` calls once per instance:

  ```python
  @dataclass
  class Order:
      id: int
      items: list[str] = field(default_factory=list)
  ```

  A hand-written `__init__` with a `None` sentinel also passes the tests, but it throws away what `@dataclass` generates for you. You have to keep it in step with the fields by hand, and a renamed parameter (`id_` for `id`) makes `Order(id=1)` fail while `repr()` still prints `id=1`. Use the `None` sentinel in plain functions and classes, and `default_factory` in dataclasses.
- **`Money`, `frozen=True`**: assigning to a field raises `FrozenInstanceError`. It also makes instances hashable: a plain `@dataclass` generates `__eq__` and sets `__hash__` to `None`, because a mutable object whose hash depends on its fields could get lost in a dict. With `frozen=True`, `@dataclass` generates a `__hash__` from the fields, so equal instances find the same dict entry.
- **Tests**: the type checker rejects `m.amount = 5` on a frozen dataclass, which is exactly what the test checks at runtime, so a targeted `# pyrefly: ignore[read-only]` is the right call.

## 021: Dunders

Warm-up dunder1: `__eq__`, `__hash__`, `__len__`, `__getitem__`

Make `Card` work in sets and comparisons, and make `Deck` behave like a sequence. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`Deck`, `collections.abc.Sequence`**: write `__len__` and `__getitem__`, and the ABC's mixin methods give you `__iter__`, `__contains__`, `__reversed__`, `index` and `count`. `isinstance(deck, Sequence)` is also true:

  ```python
  class Deck(Sequence[Card]):
      def __len__(self) -> int: ...
      def __getitem__(self, i): ...
  ```

  Even without the ABC, a hand-written `__iter__` isn't needed. When a class has no `__iter__`, `for` and `in` fall back to calling `__getitem__(0)`, `__getitem__(1)` and so on until `IndexError`.
- **`__getitem__`, `@typing.overload`**: a return type of `Card | list[Card]` makes every caller narrow the result, so the type checker rejects `deck[0].rank`. Overloads tie each argument type to its return type:

  ```python
  @overload
  def __getitem__(self, i: int) -> Card: ...
  @overload
  def __getitem__(self, i: slice) -> list[Card]: ...
  ```
- **Hashing a mutable object**: `__hash__` uses `rank` and `suit`, but both can be reassigned. If a card changes after it goes into a set or becomes a dict key, its hash changes and the lookup misses it. Make the fields read-only, for example with `__slots__` and properties. A `@dataclass(frozen=True)` (see 020) would generate a different repr, `Card(rank='A', suit='♠')`, so you would keep your own `__repr__`.
- **`__eq__` and `__hash__`**: returning `NotImplemented` for a non-`Card` lets Python try the other operand and then fall back to identity, so `==` returns `False`. Hashing the `(rank, suit)` tuple keeps `__hash__` consistent with `__eq__`.
- **Tests**: rewrite only the syntax. Writing `{Card(...) == Card(...), Card(...)}` instead of the original three cards builds `{True, Card(...)}`, which has 2 elements whether or not `Card` is hashable, so the test checks nothing.

## 022: Inheritance

Warm-up inheritance1: `super()`, abstract base classes

Make `Animal` abstract, fix `Dog.__init__`, and make `Puppy` reuse `Dog.speak()`. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`Animal`, `ABC` and `@abstractmethod`**: inheriting from `ABC` alone doesn't block instantiation. Python raises `TypeError` only while the class still has an abstract method left, so `speak()` must be marked `@abstractmethod`. A subclass that doesn't implement it can't be instantiated either.
- **`super()`**: `Dog.__init__` never called `Animal.__init__`, so `dog.name` didn't exist. `super().__init__(name)` fixes it. In `Puppy.speak()`, `super().speak()` looks up `Dog.speak` at call time, which is why the test that patches `Dog.speak` sees `"yip! WOOF"`. A hard-coded `"yip! woof"` would fail it.
- **`@typing.override`** (3.12+): mark `Dog.speak` and `Puppy.speak` with it. The type checker then reports an error if the base method is renamed or removed and the override silently stops overriding anything:

  ```python
  @override
  def speak(self) -> str: ...
  ```

## 023: Properties

Warm-up properties1: `@property` with validation

Make `fahrenheit` always match `celsius`, for reading and writing, and reject temperatures below absolute zero. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **Store one value and compute the other:** keeping both `_celsius` and `_fahrenheit` gives two sources of truth that every setter must keep in sync. Store only Celsius, and make `fahrenheit` a computed property:

  ```python
  @property
  def fahrenheit(self) -> float:
      return self._to_fahrenheit(self._celsius)

  @fahrenheit.setter
  def fahrenheit(self, value: float) -> None:
      self.celsius = self._to_celsius(value)
  ```

  The two can't disagree, because there is only one stored value.
- **Setters call other setters:** a first version of the Fahrenheit setter wrote `_celsius` directly, so `t.fahrenheit = -1000` set the temperature to -573 °C with no error. Assigning to `self.celsius` runs its validation. `__init__` does the same, which is why `Temperature(-300)` raises too.
- **`pytest.raises(..., match=...)`:** a bare `pytest.raises(ValueError)` passes for any `ValueError`, including one from a bug. `match=` checks the message with a regular expression, so escape values with special characters, such as the `.` in `-273.15`, with `re.escape()`, or match a shorter fragment such as `"below"`. Ruff flags the bare form as PT011, so add `match=` instead of silencing it.

## 024: Generators

Warm-up generators1: generator functions and laziness

Implement `countdown()` and `fibonacci()` as generators, and make `read_records()` lazy and skip blank and comment lines. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **Generators**: `yield` turns a function into a generator, which produces one value at a time and runs only when asked. Building a `list` and returning it, as the original `read_records()` did, reads all the input first, so the laziness test fails on the exploding second item. `yield from range(n, 0, -1)` and an infinite `while True: yield a` cover the other two.
- **Accept an `Iterable`, not a `list`**: typing `lines` as `list[str]` made Pyrefly reject the test's `itertools.chain`, and the error was silenced with `# pyrefly: ignore[bad-argument-type]`. A lazy function should accept anything you can loop over, such as a file, a generator or a list, and the type hint should say so:

  ```python
  def read_records(lines: Iterable[str]) -> Iterator[Record]: ...
  ```

  Then the suppression isn't needed. `Iterator[T]` is enough as the return type of a generator that only yields. Use `Generator` when it also uses `send()` or `return`s a value.
- **`TypedDict` for dict records**: `dict[str, int | str]` tells callers that `record["age"]` might be a `str`. A `TypedDict` gives each key its own type and still compares equal to plain dicts:

  ```python
  class Record(TypedDict):
      name: str
      age: int
  ```
- **Blank lines**: `if not line` skips only `""`. A line of spaces, or a blank line read from a file (which is `"\n"`), gets through and breaks the unpacking. Strip the line first: `line = line.strip()`.

## 025: Iterators

Warm-up iterators1: iterables vs iterators

Make `Countdown` iterable more than once, including in nested loops. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **Iterable vs iterator**: an *iterable* has `__iter__`, which returns a new iterator. An *iterator* has `__next__`, keeps its position, and stays used up once it raises `StopIteration`. `for x in c` calls `iter(c)` once and then `next()` on the result, never on `c`. The original `__iter__` returned `self`, so every loop shared one position stored on the object: the second `list(c)` was `[]`, and the inner loop used up the outer one, giving `[(2, 1)]`.
- **A generator `__iter__` is the fix, and `Countdown` needs no `__next__`**: a function that contains `yield` returns a new generator object on each call, and a generator *is* an iterator, with its own `__next__` and its own position in its local variables. `Countdown` only has to be iterable, and each loop gets its own iterator (`iter(c) is iter(c)` is `False`):

  ```python
  def __iter__(self) -> Iterator[int]:
      yield from range(self.start, 0, -1)
  ```

  `Iterator[int]` is the usual return type for `__iter__`. `Generator` adds `send()` and a return value, which aren't used here.
- **No position on the iterable**: the original `self.current` was the bug. The iterable should store only what defines it (`start`), and every bit of iteration state should live in the iterator.

## 026: `itertools`

Warm-up itertools1: `groupby`, `pairwise`, `product`, `count` + `islice`

Implement `runs()`, `neighbours()`, `all_variants()` and `squares_over()` with the `itertools` module. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`squares_over()` is a lazy pipeline:** each step is an iterator that produces a value only when the next step asks for one, so starting from the infinite `count(1)` is safe. `islice()` asks for `n` values and then stops pulling:

  ```python
  squares = (i * i for i in itertools.count(1))
  over_limit = (s for s in squares if s > limit)
  return list(itertools.islice(over_limit, n))
  ```

  Because the squares only grow, `itertools.dropwhile(lambda s: s <= limit, squares)` says the same thing: skip values until the first one over the limit, then keep everything.
- **`groupby()` groups only *consecutive* equal items:** `"abca"` gives two separate `a` groups. Sort first to group all equal items together.
- **Each `groupby()` group is an iterator over the shared input:** consume it, as `len(list(group))` does, before moving on to the next group, because advancing `groupby()` exhausts the previous group.
- **`pairwise()` and `product()` return iterators:** wrap them in `list()` when the caller needs a list, as the tests do.

## 027: Context managers

Warm-up context1: writing a context-manager class

Fix `Timer`, which swallows exceptions, and implement `Tag`, which writes its closing tag even if the block raises. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`__exit__`'s return value decides whether the exception propagates**: a truthy value suppresses it, which is why the original `return True` made `Timer` swallow the `KeyError`. Code in `__exit__` runs whether or not the block raised, so `Tag` writes its closing tag there.
- **Annotate `__exit__` as `-> None` when it never suppresses**: returning nothing propagates the exception, because `None` is falsy. `-> bool` tells type checkers that the context manager *might* swallow exceptions, so they assume code after the `with` can run even when the block raised. Pyrefly then reports a function that `return`s inside the `with` as `missing an explicit return`:

  ```python
  def __exit__(
      self,
      exc_type: type[BaseException] | None,
      exc: BaseException | None,
      tb: TracebackType | None,
  ) -> None:
      self.out.append(f"</{self.name}>")
  ```
- **`@contextlib.contextmanager` is shorter for simple cases**: a generator function with `yield` inside `try`/`finally` does the same as `Tag` without a class:

  ```python
  @contextmanager
  def tag(out: list[str], name: str) -> Iterator[None]:
      out.append(f"<{name}>")
      try:
          yield
      finally:
          out.append(f"</{name}>")
  ```

  The exercise asks for classes, which are the better fit when the object carries state for after the block, as `Timer.elapsed` does.

## 028: Context managers with `contextlib`

Warm-up context2: `contextlib.contextmanager` and `suppress`

Fix `temp_attr` so it always restores the value, and implement `first_line_or_default` with `contextlib.suppress`. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`temp_attr`**: the original restored the value after `yield`, so an exception in the block skipped it. Put the `yield` inside `try`/`finally`.
- **`suppress` and `return` work together**: when the file is missing, `open()` raises inside the `with`, `suppress` swallows the error, and execution continues after the block:

  ```python
  with suppress(FileNotFoundError), Path(path).open() as f:
      return f.readline().rstrip("\n")
  return default
  ```
- **`.strip()` removes more than the newline**: it also drops leading and trailing spaces, so `"  indented  \n"` would come back as `"indented"`. Use `.rstrip("\n")` or `.removesuffix("\n")` to remove only the newline.
- **pytest's `tmp_path` fixture replaces `tempfile.TemporaryDirectory()`**: name it as a test parameter, and pytest passes in a new, empty directory as a `Path` and cleans it up for you. To create a file, `path.write_text("hello\nworld\n")` replaces the `open()`/`write()` pair.

## 029: Decorators

Warm-up decorators1: writing a decorator with `functools.wraps`

Fix `count_calls`, which passes the arguments on wrongly and loses the function's name and docstring, so that `wrapper.calls` counts the calls. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **The original called `fn(args, kwargs)`:** that passes one tuple and one dict. Unpack them with `fn(*args, **kwargs)`, and add `@functools.wraps(fn)` to keep `__name__` and `__doc__`.
- **Type checkers can't see attributes added to a function:** `wrapper.calls = 0` works at runtime, but Pyrefly models `wrapper` as a plain function and reports `no attribute calls`. The declared return type `Callable[P, R]` hides it from callers too. There are two typed ways out.
- **A `Protocol` declares the shape of what you return:** any object with these members fits it, without inheriting from it. Cast `wrapper` to it once, under a new name, and use that name everywhere:

  ```python
  class CountedCallable[**P, R](Protocol):
      calls: int
      __name__: str

      def __call__(self, *args: P.args, **kwargs: P.kwargs) -> R: ...


  def count_calls[**P, R](fn: Callable[P, R]) -> CountedCallable[P, R]:
      @functools.wraps(fn)
      def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
          counted.calls += 1
          return fn(*args, **kwargs)

      counted = cast("CountedCallable[P, R]", wrapper)
      counted.calls = 0
      return counted
  ```

  Reusing the name, as in `wrapper = cast(...)`, doesn't work: inside the body, the checker still sees the function from the `def`.
- **A class-based decorator keeps the counter on `self`:** `__init__` runs once at decoration, `__call__` on each call, and `functools.update_wrapper(self, fn)` is `@wraps` for an object that isn't a function. Declare `__name__: str` in the class body, because `update_wrapper` sets it at runtime, where the checker can't see it.
- **Both keep the signature:** with `[**P, R]`, Pyrefly still rejects `add("x")`.
