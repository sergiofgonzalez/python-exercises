"""Warm-up inheritance1: super(), abstract base classes.

Make Animal abstract, fix Dog's __init__, and make Puppy reuse Dog.speak().
"""

from abc import ABC, abstractmethod
from typing import override
from unittest import mock

import pytest

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


class Animal(ABC):
    """Base class. It must be abstract: Animal("x") raises TypeError.

    Subclasses must implement speak().
    """

    def __init__(self, name: str) -> None:
        """Initialize an animal with a given name."""
        self.name = name

    @abstractmethod
    def speak(self) -> str:
        """Return a string representing the sound of the animal."""

    def describe(self) -> str:
        """Return a string with the animal name and its sound."""
        return f"{self.name} says {self.speak()}"


class Dog(Animal):
    """A dog as an animal with a breed."""

    def __init__(self, name: str, breed: str) -> None:
        """Initialize a dog instance with a name and a breed."""
        super().__init__(name)
        self.breed = breed

    @override
    def speak(self) -> str:
        """Return the dog's sound."""
        return "woof"


class Puppy(Dog):
    """Speaks like a Dog with "yip! " in front ("yip! woof"). Reuse Dog.speak()."""  # noqa: E501

    @override
    def speak(self) -> str:
        """Return the sound of the puppy as "yip!" in front of the dog's sound."""  # noqa: E501
        return f"yip! {super().speak()}"


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_animal_is_abstract() -> None:
    """Test that a TypeError is raised when trying to instantiate Animal."""
    with pytest.raises(TypeError):
        # pyrefly: ignore[bad-instantiation]
        Animal("generic")


def test_dog() -> None:
    """Test Dog class methods."""
    dog = Dog("rex", "lab")
    assert dog.breed == "lab"
    assert dog.describe() == "rex says woof"


def test_puppy_reuses_dog_speak() -> None:
    """Test Puppy class behavior."""
    assert Puppy("bit", "pug").speak() == "yip! woof"

    # patching Dog.speak() to return "WOOF" and checking it just adds yip! in front  # noqa: E501
    with mock.patch.object(Dog, "speak", return_value="WOOF"):
        assert Puppy("bit", "pug").speak() == "yip! WOOF"
