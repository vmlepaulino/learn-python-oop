from __future__ import annotations
from functools import total_ordering
from oop_demo.basics.catalog_item import CatalogItem


@total_ordering
class RichCatalogItem(CatalogItem):
    """Demonstrates Python's data model through dunder (magic) methods.

    Demonstrates:
    - __str__: human-readable string — used by print() and str()
    - __repr__: unambiguous developer representation — used in REPL and logs
    - __eq__ + __hash__: value equality and hashability (required pair)
    - __lt__ + @total_ordering: define one comparison, get all six for free
    - __bool__: truthiness of an object beyond None/zero checks
    """

    def __init__(self, title: str, author: str, year: int, isbn: str,
                 rating: float = 0.0) -> None:
        super().__init__(title, author, year, isbn)
        self.rating = rating

    def __str__(self) -> str:
        return f"[{self.rating:.1f}★] {self.summary()}"

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"title={self.title!r}, author={self.author!r}, "
            f"year={self.year}, isbn={self.isbn!r}, rating={self.rating})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CatalogItem):
            return NotImplemented
        return self.isbn == other.isbn  # identity is ISBN, not title or rating

    def __lt__(self, other: RichCatalogItem) -> bool:
        if not isinstance(other, RichCatalogItem):
            return NotImplemented
        return self.rating < other.rating

    def __hash__(self) -> int:
        return hash(self.isbn)  # must be consistent with __eq__

    def __bool__(self) -> bool:
        return self.rating > 0  # unrated items are falsy
