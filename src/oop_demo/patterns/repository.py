from __future__ import annotations
from abc import ABC, abstractmethod
from oop_demo.basics.catalog_item import CatalogItem


class CatalogRepository(ABC):
    """Repository pattern: abstracts storage away from business logic.

    Demonstrates:
    - Dependency Inversion Principle: high-level code depends on this abstraction,
      not on a specific storage implementation (DB, file, in-memory).
    - Swap InMemoryCatalogRepository for a SQLCatalogRepository in production
      without changing any code that uses the interface.
    """

    @abstractmethod
    def add(self, item: CatalogItem) -> None: ...

    @abstractmethod
    def get_by_isbn(self, isbn: str) -> CatalogItem | None: ...

    @abstractmethod
    def search(self, query: str) -> list[CatalogItem]: ...

    @abstractmethod
    def remove(self, isbn: str) -> bool: ...


class InMemoryCatalogRepository(CatalogRepository):
    """Concrete in-memory implementation — ideal for tests and development.

    Demonstrates:
    - __len__: makes the repository work with len() natively.
    - dict as backing store: O(1) ISBN lookups, O(n) search (acceptable for demo scale).
    """

    def __init__(self) -> None:
        self._store: dict[str, CatalogItem] = {}

    def add(self, item: CatalogItem) -> None:
        self._store[item.isbn] = item

    def get_by_isbn(self, isbn: str) -> CatalogItem | None:
        return self._store.get(isbn)

    def search(self, query: str) -> list[CatalogItem]:
        q = query.lower()
        return [
            item for item in self._store.values()
            if q in item.title.lower() or q in item.author.lower()
        ]

    def remove(self, isbn: str) -> bool:
        return self._store.pop(isbn, None) is not None

    def __len__(self) -> int:
        return len(self._store)
