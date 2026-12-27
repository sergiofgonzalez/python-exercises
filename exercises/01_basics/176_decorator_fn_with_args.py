"""Creating a decorator for functions with arguments and return values.

Exercise 175 introduced decorators, but the exercise failed when trying to
apply the decorator to functions with args.
"""

lazy from collections.abc import Callable


def announce[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    """Print the decorated function name before each call.

    Notes on the type annotations:
    - announce is annotated using ParamSpec: it lets the type checker carry the
        decorated function's exact signature through the wrapper.
    - [**P, R]: declares two type parameters. **P stands for all the parameters
        of fn (names, types, and kinds), and R for its return type.
    - *args: P.args, **kwargs: P.kwargs tells the type checker that wrapper
        accepts exactly what fn accepts, and that it forwards those arguments
        unchanged.
    """

    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        """Print the function name and invoke the function."""
        print(f">>> {fn.__name__}() invoked")
        return fn(*args, **kwargs)

    return wrapper


@announce
def say_hello() -> None:
    """Print a canned message."""
    print("Hello, world!")


@announce
def greet(name: str) -> None:
    """Print a personalized message for name."""
    print(f"Hello to {name}!")


@announce
def get_greeting(name: str, age: int) -> str:
    """Return a personalized message for name mentioning their age."""
    return f"Hello to {name} who is {age} years old."


def main() -> None:
    """Application entry point."""
    # 1. Function with no params that returns None
    say_hello()
    print("-" * 35)

    # 2. Function with params that returns None
    greet("Alice")
    print("-" * 35)

    # 3. Function with params that returns
    print(f"{get_greeting('Bob', 18) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
