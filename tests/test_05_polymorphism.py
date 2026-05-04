"""
Module 05 — Polymorphism
========================
Tests for: __str__, __repr__, __eq__ (ISBN-based identity), __lt__ + @total_ordering,
__hash__ (set membership), and __bool__ (truthiness).
"""

from oop_demo.polymorphism.rich_item import RichCatalogItem


def test_str_shows_rating_and_star_symbol():
    item = RichCatalogItem("Dune", "Herbert", 1965, "001", rating=4.5)
    text = str(item)
    assert "4.5" in text
    assert "★" in text


def test_str_includes_title_and_author():
    item = RichCatalogItem("Dune", "Herbert", 1965, "001", rating=4.5)
    assert "Dune" in str(item)
    assert "Herbert" in str(item)


def test_repr_contains_class_name():
    item = RichCatalogItem("Dune", "Herbert", 1965, "001", rating=4.5)
    assert "RichCatalogItem" in repr(item)


def test_repr_contains_all_fields():
    item = RichCatalogItem("Dune", "Herbert", 1965, "001", rating=4.5)
    r = repr(item)
    assert "title='Dune'" in r
    assert "rating=4.5" in r


def test_equality_based_on_isbn_not_rating():
    a = RichCatalogItem("Dune", "Herbert", 1965, "001", rating=3.0)
    b = RichCatalogItem("Dune", "Herbert", 1965, "001", rating=5.0)
    assert a == b  # same ISBN — different ratings do not matter


def test_inequality_for_different_isbn():
    a = RichCatalogItem("A", "X", 2020, "001")
    b = RichCatalogItem("B", "Y", 2021, "002")
    assert a != b


def test_less_than_by_rating():
    low = RichCatalogItem("A", "X", 2020, "001", rating=2.0)
    high = RichCatalogItem("B", "Y", 2020, "002", rating=4.5)
    assert low < high


def test_greater_than_derived_from_total_ordering():
    low = RichCatalogItem("A", "X", 2020, "001", rating=2.0)
    high = RichCatalogItem("B", "Y", 2020, "002", rating=4.5)
    assert high > low


def test_sorted_orders_by_rating_ascending():
    items = [
        RichCatalogItem("C", "X", 2020, "003", rating=3.0),
        RichCatalogItem("A", "X", 2020, "001", rating=5.0),
        RichCatalogItem("B", "X", 2020, "002", rating=1.0),
    ]
    assert [i.rating for i in sorted(items)] == [1.0, 3.0, 5.0]


def test_bool_false_when_unrated():
    item = RichCatalogItem("A", "X", 2020, "001", rating=0.0)
    assert not item


def test_bool_true_when_rated():
    item = RichCatalogItem("A", "X", 2020, "001", rating=0.1)
    assert item


def test_hashable_for_set_membership():
    a = RichCatalogItem("A", "X", 2020, "001", rating=3.0)
    b = RichCatalogItem("A", "X", 2020, "001", rating=5.0)
    s = {a, b}
    assert len(s) == 1  # same ISBN = same hash = deduplicated


def test_usable_as_dict_key():
    a = RichCatalogItem("A", "X", 2020, "001", rating=3.0)
    d = {a: "some value"}
    assert d[a] == "some value"
