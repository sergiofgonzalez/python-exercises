---
name: review-fix
description: Review the user's fix of a 02_fixing_code exercise (the NNNs_ file). Grade it 0-10, give guidance without changing the code, and when the user is done, write the exercise's README section around what they missed. Use when the user asks to review, grade or re-review a 02_fixing_code exercise, such as "review 020s" or "I fixed it, check again".
argument-hint: "[exercise number]"
---

# Review a fixing-code exercise

Each exercise in `02_fixing_code/` comes in two files:

- **`NNN_name.py`** is the original, broken file, with short guidance in its docstrings: what to fix and how the result should behave.
- **`NNNs_name.py`** is the user's solution. It must pass the tests, with the tests rewritten in pytest. It should follow the guidance where it can.

The user is learning. **Never edit their `.py` files.** The only file you edit is `02_fixing_code/README.md`. Run every command from `02_fixing_code/`. If no exercise is given, use the file open in the IDE, else ask.

## 1. Check it

Run these and report every failure:

```sh
uv run pytest NNNs_name.py
uv run ruff check NNNs_name.py
uv run ruff format --check NNNs_name.py
uv run pyrefly check NNNs_name.py
```

Read the original and the solution side by side. Work out the feature the exercise is about from its title, its docstrings and whatever the original imports. Then check whether the solution uses that feature or works around it. A workaround that passes the tests usually means the user didn't know the feature, and that's the most useful thing to teach. Then look for:

- **Idioms and modern Python:** the `requires-python` in `pyproject.toml` is the target. Name the newer or more idiomatic API when there is one.
- **Type hints:** on every parameter and return value, and parameterized generics (`list[str]`, not `list`). Prefer `collections.abc` types for parameters.
- **Docs:** Google-style docstrings. A summary line says what the function does or what the class *is*, in one short line. Behaviour goes in the body. `# noqa` that hides an issue you could fix, such as an overlong docstring, is a finding.
- **Tests:** idiomatic pytest: plain `assert`, `pytest.raises`, fixtures, `parametrize` where it removes repetition.

## 2. Grade and give guidance

Start with a score from 0 to 10 and one sentence on why. **If all tests pass, the score is at least 5.**

- **Below 5:** tests fail or it doesn't run.
- **5–6:** tests pass, but it works around the feature the exercise is about, or several parts aren't idiomatic.
- **7–8:** uses the intended feature, with a few small improvements left.
- **9–10:** nothing, or almost nothing, to change.

Then list what to change, most important first. For each item, give the `file:line` and say what's wrong. Explain the idiom or API and why it's better. Name the fix, but don't write the corrected code: a one-line snippet is fine only when it's the clearest way to name an idiom. Give praise in one line, and only for something worth repeating.

On a re-review, say which earlier items are fixed and which remain, then give the new score.

## 3. Write the README section

Do this once the user is done: when they say so, or when a re-review scores 8 or more. Add or update the `## NNN:` section in `02_fixing_code/README.md`, following the format of the sections around it:

```markdown
## NNN: Title

Warm-up name: topics, from the original module docstring

One-sentence task. Also, rewrite the test using pytest and add type hints when necessary.

### Solution

- **`name`**: why the original was wrong, and the fix.
```

In the Solution section, focus on what the user missed during the reviews: a feature they didn't know, or an idiom they worked around. For those, explain the problem, show a short snippet of the idiomatic version, and say why it beats their workaround. Cover what they already got right in a short bullet, or leave it out. Keep the section concise, and don't restate the whole solution.
