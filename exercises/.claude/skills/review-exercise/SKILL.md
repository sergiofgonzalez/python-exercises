---
name: review-exercise
description: Review the user's implementation of a Python exercise in this repo. Score it 0-10, list what to improve without fixing the code, rewrite the exercise's README write-up when it needs it, and keep TOC.md in step with the exercise's section. Use when the user asks to review, check, grade or re-review an exercise, such as "review 132" or "I fixed it, check again".
argument-hint: "[exercise number or file]"
---

# Review an exercise

The user is learning Python by solving these exercises. **Never edit their `.py` files.** Explain what to change and why, and leave the change to them. The only files you edit are the folder's `README.md` and `TOC.md`. The one change you may make to an exercise file is renaming it to fix its section (step 5), and only after the user agrees.

## 1. Find the exercise

- Each folder (`01_basics/`, `02_fixing_code/`, ...) has its own `pyproject.toml`, `.venv` and `README.md`. Run every command from the exercise's folder.
- `01_basics/NNN_section_name.py` is the user's solution. For `02_fixing_code/` exercises, use the `review-fix` skill instead.
- The exercise statement is the `## NNN: ...` section of the README.
- If no exercise is given, use the file open in the IDE, else ask.

## 2. Check it

Run these and report every failure:

```sh
uv run ruff check FILE
uv run ruff format --check FILE
uv run pyrefly check FILE
```

Then run the program. If the program writes files, run a copy from the scratchpad on a copy of its data, not on the real `data/` folder. Run it from another folder too, to catch paths built from the current directory.

Read the code against the statement, then look for, in this order:

1. **Bugs:** wrong output, off-by-one errors, crashes on a fresh clone or a missing folder, unhandled edge cases the statement implies.
2. **Idioms and modern Python:** the project targets the `requires-python` in `pyproject.toml`, so flag older patterns when a newer one is clearer (`pathlib` over `os.path`, `X | None`, `match`, f-strings, `enumerate(start=1)`, `Path.copy`, and so on).
3. **Type hints:** on every function's parameters and return value, and wherever inference can't work out the type. Prefer `collections.abc` types for parameters.
4. **Docs:** Google-style docstrings (the Ruff convention here) on the module and every function. A docstring says what the function does and returns, in the imperative ("Return the ...", not "This function is a ..."). It documents `Args:`, `Returns:` and `Raises:` when they aren't obvious. The exception is `main()`: its docstring is always `"""Application entry point."""`, so don't flag it. Comments explain why, not what the code already says. Names are descriptive and match what they hold.
5. **Best practices:** a `main()` with an `if __name__ == "__main__":` guard, constants in UPPER_CASE at module level, no magic values, small functions.

List each Ruff or Pyrefly finding once, and don't nitpick style the formatter owns. Don't mark down what the statement explicitly asks for, even when real code would do it differently: mention the alternative in one line at most, or in the README's Solution section.

## 3. Report

Start with a score from 0 to 10 and one sentence on why:

- **0:** it doesn't run or doesn't solve the exercise.
- **5:** works, but has bugs in edge cases or several non-idiomatic parts.
- **8:** correct and idiomatic, with a few small improvements.
- **10:** nothing to change.

Then list what to change, most important first. For each item give the line (`file:line`), what's wrong, and why it matters or what it teaches. Name the fix or the API to use, but don't write the corrected code for them. A one-line snippet is fine when it's the clearest way to name an idiom. Keep praise to one line, and only for something worth repeating.

On a re-review, say which earlier items are fixed and which remain, then give the new score.

## 4. Update the README write-up

Only when the implementation works (score 7 or more), and only if the write-up needs it. The first write-up is often rough: unclear wording, typos, names or paths that don't match the real data, a missing example. If it's already clear and correct, leave it alone and say so.

When you rewrite it, keep it concise and match the other sections:

- `## NNN: Title` heading, the same level as the sections around it.
- A short statement of the task, plus an example (a table or a code block) that matches the real data.
- Hints go in a `| HINT: |` table:

  ```markdown
  | HINT: |
  | :---- |
  | ... |
  ```

- Add a `### Solution` section only for gotchas worth knowing, such as a pitfall the user hit. Use short bullets and don't restate the code.

On a re-review, update the write-up again only if the fixes changed something it says.

## 5. Validate the section and update the TOC

Exercise files are named `NNN_section_name.py`. The section is the word after the number: one lowercase word, in the singular (`list`, not `lists`). The folder's `TOC.md` groups the exercises by section, one `## Heading` per section:

| Prefix | TOC heading |
| :----- | :---------- |
| `hello` | Hello, Python! |
| `function` | Functions |
| `number` | Numbers |
| `builtin` | Built-in functions |
| `list` | Lists |
| `string` | Strings |
| `tuple` | Tuples |
| `set` | Sets |
| `dict` | Dictionaries |
| `range` | Ranges |
| `comprehension` | Comprehensions |
| `generator` | Generators |
| `zip` | `zip()` |
| `oop` | Object-oriented programming |
| `module` | Modules and packages |
| `docstring` | Docstrings |
| `type` | Type hints |
| `file` | Files and paths |
| `ctxmgr` | Context managers |
| `os` | Exiting a program |
| `datetime` | Dates and times |
| `operator` | Operators |
| `bool` | Booleans |
| `enum` | Enums |
| `cli` | Command-line input |
| `loop` | Loops |
| `variable` | Variables |
| `decorator` | Decorators |
| `exception` | Exceptions |
| `regex` | Regular expressions |

1. **Check the prefix.** It must be one of the prefixes above, in the singular, and fit what the exercise is about. If it doesn't (a plural, an abbreviation such as `func` for `function`, or a section that doesn't match the topic), say so in the report and propose the new name. Rename the file only after the user agrees, and then also update every reference to the old name: `README.md`, `TOC.md`, other exercises, and `data/` folders named after the exercise.
2. **A new section.** If no prefix fits, ask the user for the prefix and the TOC heading. Then add a row to the table above, and add the heading to `TOC.md` where the section's lowest exercise number puts it: sections are ordered by the number of their first exercise.
3. **Update `TOC.md`.** Make sure the exercise is listed under its section, in number order, as `- [NNN: Title](NNN_section_name.py)`. The title is the README heading's title, with its first letter capitalized. When step 4 changes the heading, change the TOC entry to match. When the TOC needs no change, say so in one line.
