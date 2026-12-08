# Misc Python Exercises
> Hands-on Python exercises with worked solutions, grouped into sections by topic. They target Python 3.15 and use modern tooling such as `uv`, Ruff and Pyrefly.


Each of the sections use their own virtual environment with their corresponding `pyproject.toml`.

If you wish to update the dependencies to more modern versions use `uv tree` followed by `uv add`, for example:

```shell
# check latest versions
$ uv tree --outdated --depth 1
exercises v0.1.0
├── pyrefly v1.5.0 (group: dev) (latest: v1.5.2)
└── ruff v0.17.6 (group: dev)

# re-add the new versions
$ uv add --dev "pyrefly>=1.5.2"
```


## Sections

### [01 - The basics](exercises/01_basics/README.md)

Warm-up exercises covering environment setup with `uv`, Ruff and Pyrefly, then a tour of Python language features.

### [02 - Fixing code](exercises/02_fixing_code/README.md)

Additional Python exercises consisting of reading existing Python code and fixing the program until the code passes.