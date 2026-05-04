"""
Module 01 — Basics
==================
Tests for: CatalogItem class, instance attributes, class variables,
instance methods, classmethods, and default arguments.
"""

from oop_demo.basics.catalog_item import CatalogItem


def test_instance_attributes():
    item = CatalogItem("Dune", "Frank Herbert", 1965, "978-0441013593")
    assert item.title == "Dune"
    assert item.author == "Frank Herbert"
    assert item.year == 1965
    assert item.isbn == "978-0441013593"


def test_class_variable_shared_across_instances():
    a = CatalogItem("A", "Auth", 2000, "111")
    b = CatalogItem("B", "Auth", 2001, "222")
    # Both instances and the class itself see the same value
    assert a.library_name == b.library_name == CatalogItem.library_name


def test_instance_assignment_shadows_class_variable():
    item = CatalogItem("A", "Auth", 2000, "111")
    item.library_name = "My Custom Library"
    # The class-level value is untouched; only this instance has a local override
    assert CatalogItem.library_name != item.library_name


def test_summary_format():
    item = CatalogItem("Dune", "Frank Herbert", 1965, "978-0441013593")
    summary = item.summary()
    assert "Dune" in summary
    assert "Frank Herbert" in summary
    assert "1965" in summary


def test_is_recent_returns_false_for_old_item():
    item = CatalogItem("Old Book", "Author", 2010, "000")
    assert not item.is_recent()


def test_is_recent_returns_true_for_new_item():
    item = CatalogItem("New Book", "Author", 2023, "001")
    assert item.is_recent()


def test_is_recent_custom_threshold():
    item = CatalogItem("Book", "Author", 2015, "002")
    assert item.is_recent(threshold=2010)
    assert not item.is_recent(threshold=2020)


def test_from_dict_classmethod():
    data = {"title": "1984", "author": "Orwell", "year": 1949, "isbn": "978-0451524935"}
    item = CatalogItem.from_dict(data)
    assert item.title == "1984"
    assert item.year == 1949
    assert isinstance(item, CatalogItem)
