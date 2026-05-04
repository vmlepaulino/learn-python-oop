from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


class Borrowable(ABC):
    """Abstract Base Class defining the contract every borrowable item must fulfil.

    Demonstrates:
    - ABC enforces that subclasses implement every @abstractmethod before instantiation.
    - @abstractmethod on a @property enforces a computed attribute contract.
    - This is nominal subtyping: classes must explicitly inherit from Borrowable.
    """

    @abstractmethod
    def borrow(self, member_id: str) -> bool:
        """Attempt to borrow the item. Returns True on success."""

    @abstractmethod
    def return_item(self, member_id: str) -> bool:
        """Return the item. Returns True if the member was the current borrower."""

    @property
    @abstractmethod
    def is_available(self) -> bool:
        """True when no member currently holds this item."""


@runtime_checkable
class Searchable(Protocol):
    """Structural Protocol: any object that has title + author + matches() qualifies.

    Demonstrates:
    - Protocols enable duck-typing with static analysis support (PEP 544).
    - @runtime_checkable allows isinstance() checks at runtime.
    - No inheritance required — if it walks like a Searchable, it is one.
    """

    title: str
    author: str

    def matches(self, query: str) -> bool:
        """Return True if query text matches this item."""
