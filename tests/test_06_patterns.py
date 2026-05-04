"""
Module 06 — Design Patterns
===========================
Tests for:
  Factory   — centralised creation, open/closed extension via register()
  Observer  — loose-coupled event broadcasting, subscribe/unsubscribe
  Repository — storage abstraction, in-memory concrete implementation
"""

import pytest
from oop_demo.basics.catalog_item import CatalogItem
from oop_demo.inheritance.media import Book, DVD, Magazine
from oop_demo.patterns.factory import MediaFactory
from oop_demo.patterns.observer import AuditLog, BorrowEvent, LibraryEventBus, OverdueNotifier
from oop_demo.patterns.repository import InMemoryCatalogRepository


# ---------------------------------------------------------------------------
# Factory
# ---------------------------------------------------------------------------

def test_factory_creates_correct_book_type():
    book = MediaFactory.create(
        "book", title="Dune", author="Herbert", year=1965, isbn="001", pages=412, genre="Sci-Fi"
    )
    assert isinstance(book, Book)


def test_factory_creates_correct_magazine_type():
    mag = MediaFactory.create(
        "magazine", title="Wired", author="Various", year=2024, isbn="002", issue=1, frequency="Monthly"
    )
    assert isinstance(mag, Magazine)


def test_factory_is_case_insensitive():
    book = MediaFactory.create(
        "BOOK", title="X", author="Y", year=2020, isbn="003", pages=100, genre="Test"
    )
    assert isinstance(book, Book)


def test_factory_raises_on_unknown_type():
    with pytest.raises(ValueError, match="Unknown media type"):
        MediaFactory.create("vinyl", title="Abbey Road", author="Beatles", year=1969, isbn="004")


def test_factory_register_extends_without_modification():
    class Podcast(CatalogItem):
        pass

    MediaFactory.register("podcast", Podcast)
    pod = MediaFactory.create("podcast", title="My Pod", author="Host", year=2024, isbn="pod001")
    assert isinstance(pod, Podcast)


# ---------------------------------------------------------------------------
# Observer
# ---------------------------------------------------------------------------

def test_audit_log_records_borrow_event():
    bus = LibraryEventBus()
    log = AuditLog()
    bus.subscribe(log)
    bus.publish(BorrowEvent("M001", "isbn-001", "borrow"))
    assert len(log.entries) == 1
    assert "M001" in log.entries[0]
    assert "isbn-001" in log.entries[0]


def test_multiple_observers_all_notified():
    bus = LibraryEventBus()
    log = AuditLog()
    notifier = OverdueNotifier()
    bus.subscribe(log)
    bus.subscribe(notifier)
    bus.publish(BorrowEvent("M001", "isbn-001", "borrow"))
    assert len(log.entries) == 1
    assert len(notifier.notifications) == 1


def test_unsubscribed_observer_not_notified():
    bus = LibraryEventBus()
    log = AuditLog()
    bus.subscribe(log)
    bus.unsubscribe(log)
    bus.publish(BorrowEvent("M001", "isbn-001", "borrow"))
    assert len(log.entries) == 0


def test_overdue_notifier_only_triggers_on_borrow():
    bus = LibraryEventBus()
    notifier = OverdueNotifier()
    bus.subscribe(notifier)
    bus.publish(BorrowEvent("M001", "isbn-001", "return"))  # return event — no notification
    assert len(notifier.notifications) == 0


# ---------------------------------------------------------------------------
# Repository
# ---------------------------------------------------------------------------

def test_repository_add_and_retrieve_by_isbn():
    repo = InMemoryCatalogRepository()
    book = Book("Clean Code", "Martin", 2008, "isbn-001", 431, "Software")
    repo.add(book)
    assert repo.get_by_isbn("isbn-001") is book


def test_repository_returns_none_for_missing_isbn():
    repo = InMemoryCatalogRepository()
    assert repo.get_by_isbn("does-not-exist") is None


def test_repository_search_by_title():
    repo = InMemoryCatalogRepository()
    repo.add(Book("Clean Code", "Martin", 2008, "isbn-001", 431, "Software"))
    repo.add(Book("Clean Architecture", "Martin", 2017, "isbn-002", 432, "Software"))
    repo.add(Book("Dune", "Herbert", 1965, "isbn-003", 412, "Sci-Fi"))
    results = repo.search("clean")
    assert len(results) == 2


def test_repository_search_by_author():
    repo = InMemoryCatalogRepository()
    repo.add(Book("Clean Code", "Martin", 2008, "isbn-001", 431, "Software"))
    repo.add(Book("Dune", "Herbert", 1965, "isbn-002", 412, "Sci-Fi"))
    results = repo.search("martin")
    assert len(results) == 1


def test_repository_remove_returns_true():
    repo = InMemoryCatalogRepository()
    repo.add(Book("Clean Code", "Martin", 2008, "isbn-001", 431, "Software"))
    assert repo.remove("isbn-001") is True
    assert repo.get_by_isbn("isbn-001") is None


def test_repository_remove_missing_returns_false():
    repo = InMemoryCatalogRepository()
    assert repo.remove("nonexistent") is False


def test_repository_len():
    repo = InMemoryCatalogRepository()
    repo.add(Book("A", "X", 2020, "001", 100, "Test"))
    repo.add(Book("B", "Y", 2021, "002", 200, "Test"))
    assert len(repo) == 2
