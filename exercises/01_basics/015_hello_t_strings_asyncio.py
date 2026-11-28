"""Illustrates how to work with t-strings in asyncio programs."""

import asyncio
from pprint import pprint
lazy from string.templatelib import Template


async def get_name() -> str:
    """Returns a string asynchronously simulating an I/O operation."""
    print(">>> Waiting for 0.5 seconds: ", end="")
    await asyncio.sleep(0.5)
    print("done!")
    return "Alice"


async def greeting_template() -> Template:
    """Returns a template with a greeting whose placeholders awaits."""
    return t"Hello, {await get_name()}"


async def main() -> None:
    """Async application entry point."""
    t_str = await greeting_template()
    pprint(t_str)


if __name__ == "__main__":
    # start the evt loop in the current thread and schedule main() to run.
    asyncio.run(main())
