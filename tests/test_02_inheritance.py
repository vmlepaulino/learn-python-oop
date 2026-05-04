"""
Module 02 — Inheritance
=======================
Tests for: single inheritance (Book, Magazine, DVD → CatalogItem),
multi-level inheritance (AudioBook → Book → CatalogItem),
super() call chains, method overriding, and MRO.
"""

from oop_demo.basics.catalog_item import CatalogItem
from oop_demo.inheritance.media import AudioBook, Book, DVD, Magazine


def test_book_is_instance_of_catalog_item(sample_book):
    assert isinstance(sample_book, CatalogItem)


def test_audiobook_satisfies_full_hierarchy(sample_audiobook):
    assert isinstance(sample_audiobook, CatalogItem)
    assert isinstance(sample_audiobook, Book)
    assert isinstance(sample_audiobook, AudioBook)


def test_book_summary_includes_genre_and_pages(sample_book):
    summary = sample_book.summary()
    assert "Software" in summary
    assert "431" in summary


def test_magazine_summary_includes_issue_number(sample_magazine):
    assert "#42" in sample_magazine.summary()


def test_dvd_summary_includes_rating(sample_dvd):
    assert "PG-13" in sample_dvd.summary()


def test_audiobook_summary_includes_narrator(sample_audiobook):
    assert "Louis Caipa" in sample_audiobook.summary()


def test_audiobook_summary_includes_duration(sample_audiobook):
    # 480 min = 8h 0m
    summary = sample_audiobook.summary()
    assert "8h" in summary


def test_super_call_chain_preserves_base_data(sample_audiobook):
    # AudioBook.summary() → Book.summary() → CatalogItem.summary()
    summary = sample_audiobook.summary()
    assert "Atomic Habits" in summary
    assert "James Clear" in summary
    assert "Self-Help" in summary


def test_mro_order_is_most_derived_first():
    mro = AudioBook.__mro__
    assert mro.index(AudioBook) < mro.index(Book) < mro.index(CatalogItem)


def test_subclass_can_access_parent_attributes(sample_book):
    # isbn and year come from CatalogItem.__init__ via super()
    assert sample_book.isbn == "978-0132350884"
    assert sample_book.year == 2008
