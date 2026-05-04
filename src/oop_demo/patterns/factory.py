from __future__ import annotations
from typing import Any
from oop_demo.basics.catalog_item import CatalogItem
from oop_demo.inheritance.media import Book, Magazine, AudioBook, DVD


_REGISTRY: dict[str, type[CatalogItem]] = {
    "book": Book,
    "magazine": Magazine,
    "audiobook": AudioBook,
    "dvd": DVD,
}


class MediaFactory:
    """Factory pattern: centralises object creation and decouples callers from concrete types.

    Demonstrates:
    - Open/Closed Principle: extend the factory via register() without modifying create().
    - @staticmethod vs @classmethod: create() needs no class state; register() mutates module-level registry.
    - Type safety: return type is always CatalogItem regardless of concrete class.
    """

    @staticmethod
    def create(media_type: str, **kwargs: Any) -> CatalogItem:
        key = media_type.lower()
        cls = _REGISTRY.get(key)
        if cls is None:
            raise ValueError(
                f"Unknown media type {media_type!r}. Known types: {sorted(_REGISTRY)}"
            )
        return cls(**kwargs)

    @classmethod
    def register(cls, media_type: str, klass: type[CatalogItem]) -> None:
        """Register a new media type without touching the factory logic."""
        _REGISTRY[media_type.lower()] = klass
