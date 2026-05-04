from oop_demo.basics.catalog_item import CatalogItem


class Book(CatalogItem):
    """Single inheritance: Book extends CatalogItem.

    Demonstrates: super().__init__(), method overriding, extending parent summary.
    """

    def __init__(self, title: str, author: str, year: int, isbn: str,
                 pages: int, genre: str) -> None:
        super().__init__(title, author, year, isbn)
        self.pages = pages
        self.genre = genre

    def summary(self) -> str:
        return f"{super().summary()} [{self.genre}, {self.pages} pages]"


class Magazine(CatalogItem):
    def __init__(self, title: str, author: str, year: int, isbn: str,
                 issue: int, frequency: str) -> None:
        super().__init__(title, author, year, isbn)
        self.issue = issue
        self.frequency = frequency

    def summary(self) -> str:
        return f"{super().summary()} — Issue #{self.issue} ({self.frequency})"


class AudioBook(Book):
    """Multi-level inheritance: AudioBook → Book → CatalogItem.

    Demonstrates: __mro__ (Method Resolution Order) in action.
    Each super() call walks the MRO chain automatically.
    """

    def __init__(self, title: str, author: str, year: int, isbn: str,
                 pages: int, genre: str, duration_minutes: int, narrator: str) -> None:
        super().__init__(title, author, year, isbn, pages, genre)
        self.duration_minutes = duration_minutes
        self.narrator = narrator

    def summary(self) -> str:
        hours, mins = divmod(self.duration_minutes, 60)
        return f"{super().summary()} | Narrated by {self.narrator} ({hours}h {mins}m)"


class DVD(CatalogItem):
    def __init__(self, title: str, author: str, year: int, isbn: str,
                 runtime_minutes: int, rating: str) -> None:
        super().__init__(title, author, year, isbn)
        self.runtime_minutes = runtime_minutes
        self.rating = rating

    def summary(self) -> str:
        return f"{super().summary()} [{self.rating}, {self.runtime_minutes} min]"
