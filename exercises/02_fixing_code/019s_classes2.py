"""Warm-up classes2: class attributes vs instance attributes.

Each team needs its own members list, and Team.created must count all teams
ever created.
"""

from typing import ClassVar

import pytest

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


class Team:
    """Team of people.

    Attributes:
        created: Class attribute. How many teams have been created; shared by
            every team.
        name: The name of the team.
        members: The names of the team's members, in the order they were added.
            Each team has its own list of members.
    """

    created: ClassVar[int] = 0
    members: list[str]

    def __init__(self, name: str) -> None:
        """Initialize a team."""
        self.name = name
        self.members = []
        Team.created += 1

    def add(self, person: str) -> None:
        """Add a new member to the team."""
        self.members.append(person)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def setup() -> None:
    """Initialize the created class attribute to 0."""
    Team.created = 0


def test_members_are_per_team() -> None:
    """Test that members added to teams are per-team."""
    a, b = Team("a"), Team("b")
    a.add("ann")
    assert a.members == ["ann"]
    assert b.members == []


def test_created_counts_all_teams() -> None:
    """Test that Team.created tracks the number of teams created."""
    Team("a")
    Team("b")
    assert Team.created == 2  # noqa: PLR2004
