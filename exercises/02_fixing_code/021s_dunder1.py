"""Warm-up dunder1: __eq__, __hash__, __len__, __getitem__.

Make Card work in sets and comparisons, and make Deck behave like a
sequence.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

lazy from collections.abc import Iterable, Iterator


class Card:
    """Card("A", "♠"). Equal cards compare equal and work in sets / as dict keys.

    Comparing with a non-Card returns False (no exception). repr: Card('A', '♠')

    Attributes:
        rank: the rank of the card "0".."10", "J", "Q", "K", "A"; no validation.
        suit: the suit of the card, ♠ for clubs, ♥ for hearts, etc.
    """  # noqa: E501

    def __init__(self, rank: str, suit: str) -> None:
        """Initialize a Card instance."""
        self.rank = rank
        self.suit = suit

    def __eq__(self, other: object) -> bool:
        """If same type, compare rank and suit, False otherwise."""
        if not isinstance(other, Card):
            return NotImplemented
        return self.rank == other.rank and self.suit == other.suit

    def __hash__(self) -> int:
        """Return a hash of the rank and suit."""
        return hash((self.rank, self.suit))

    def __repr__(self) -> str:
        """Return a developer-facing representation of the instance."""
        class_name = type(self).__name__
        fields = ", ".join(f"{v!r}" for v in self.__dict__.values())
        return f"{class_name}({fields})"


class Deck:
    """len(deck), deck[0], deck[-1], `for card in deck` and `card in deck` must all work.

    Attributes:
        cards: The sequence of cards that are part of the deck.
    """  # noqa: E501

    def __init__(self, cards: Iterable[Card]) -> None:
        """Initialize a Deck instance."""
        self.cards = list(cards)

    def __len__(self) -> int:
        """Return the len of by delegating to its cards internal list len."""
        return len(self.cards)

    def __getitem__(self, i: int | slice) -> Card | list[Card]:
        """Return the item/slice by delegating to the underlying __getitem__."""  # noqa: E501
        return self.cards[i]

    def __iter__(self) -> Iterator[Card]:
        """Return an Iterator by delegating to the cards iterable."""
        return iter(self.cards)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_equality_and_hashing() -> None:
    """Test Card class behavior with respect to equality (own type) and hashing."""  # noqa: E501
    assert Card("A", "♠") == Card("A", "♠")
    assert Card("A", "♠") != Card("K", "♠")
    assert len({Card("A", "♠") == Card("A", "♠"), Card("K", "♥")}) == 2  # noqa: PLR2004


def test_compare_with_other_type() -> None:
    """Test Card class behavior equality with other types."""
    assert Card("A", "♠") != "A♠"


def test_repr() -> None:
    """Test Card's repr() method."""
    assert repr(Card("A", "♠")) == "Card('A', '♠')"


def test_deck_is_a_sequence() -> None:
    """Test the Deck class and that it behaves as a sequence."""
    deck = Deck([Card("A", "♠"), Card("K", "♥")])
    assert len(deck) == 2  # noqa: PLR2004
    assert deck[-1] == Card("K", "♥")
    assert list(deck) == [Card("A", "♠"), Card("K", "♥")]
    assert Card("K", "♥") in deck
