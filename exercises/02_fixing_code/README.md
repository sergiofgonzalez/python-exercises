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
