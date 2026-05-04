from oop_demo.abstraction.interfaces import Borrowable
from oop_demo.inheritance.media import Book


class BorrowableBook(Borrowable, Book):
    """Concrete class combining the Borrowable contract with the Book domain model.

    Demonstrates:
    - Multiple inheritance: satisfies both Borrowable ABC and Book hierarchy.
    - Python's MRO (C3 linearisation) resolves method lookup order safely.
    - Implements the Searchable Protocol structurally (no explicit Protocol inheritance needed).
    """

    def __init__(self, title: str, author: str, year: int, isbn: str,
                 pages: int, genre: str) -> None:
        Book.__init__(self, title, author, year, isbn, pages, genre)
        self._current_borrower: str | None = None

    @property
    def is_available(self) -> bool:
        return self._current_borrower is None

    def borrow(self, member_id: str) -> bool:
        if not self.is_available:
            return False
        self._current_borrower = member_id
        return True

    def return_item(self, member_id: str) -> bool:
        if self._current_borrower != member_id:
            return False
        self._current_borrower = None
        return True

    def matches(self, query: str) -> bool:
        q = query.lower()
        return q in self.title.lower() or q in self.author.lower() or q in self.genre.lower()
