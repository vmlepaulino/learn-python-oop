class CatalogItem:
    """Base entity for all library catalog items.

    Demonstrates: instance attributes, class variables, instance methods,
    class methods (@classmethod), and basic encapsulation of state.
    """

    library_name: str = "Python Learning Library"  # class variable — shared across all instances

    def __init__(self, title: str, author: str, year: int, isbn: str) -> None:
        self.title = title
        self.author = author
        self.year = year
        self.isbn = isbn

    def summary(self) -> str:
        return f"{self.title} by {self.author} ({self.year})"

    def is_recent(self, threshold: int = 2020) -> bool:
        return self.year >= threshold

    @classmethod
    def from_dict(cls, data: dict) -> "CatalogItem":
        """Alternative constructor — a common classmethod pattern."""
        return cls(data["title"], data["author"], data["year"], data["isbn"])
