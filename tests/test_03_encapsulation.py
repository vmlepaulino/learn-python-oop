"""
Module 03 — Encapsulation
=========================
Tests for: private name mangling (__balance), protected convention (_borrowed_items),
@property read-only access, defensive copies, and borrow/return rules.
"""

import pytest
from oop_demo.basics.catalog_item import CatalogItem
from oop_demo.encapsulation.member import Member


def test_initial_balance_is_zero(sample_member):
    assert sample_member.balance == 0.0


def test_private_attribute_not_accessible_by_dunder_name(sample_member):
    with pytest.raises(AttributeError):
        _ = sample_member.__balance  # Python mangles this to _Member__balance


def test_private_attribute_accessible_via_mangled_name(sample_member):
    # Name mangling is a deterrent, not true security — accessible if you know the pattern
    assert sample_member._Member__balance == 0.0


def test_add_fine_increases_balance(sample_member):
    sample_member.add_fine(5.0)
    assert sample_member.balance == 5.0


def test_add_fine_raises_on_non_positive(sample_member):
    with pytest.raises(ValueError):
        sample_member.add_fine(-1.0)

    with pytest.raises(ValueError):
        sample_member.add_fine(0.0)


def test_pay_fine_reduces_balance(sample_member):
    sample_member.add_fine(10.0)
    paid = sample_member.pay_fine(6.0)
    assert paid == 6.0
    assert sample_member.balance == 4.0


def test_pay_fine_capped_at_current_balance(sample_member):
    sample_member.add_fine(5.0)
    paid = sample_member.pay_fine(100.0)
    assert paid == 5.0
    assert sample_member.balance == 0.0


def test_can_borrow_blocked_when_balance_exceeds_limit(sample_member):
    sample_member.add_fine(51.0)  # default credit_limit is 50.0
    assert not sample_member.can_borrow()


def test_borrowed_items_returns_defensive_copy(sample_member):
    book = CatalogItem("Test", "Author", 2020, "999")
    sample_member.borrow(book)
    external_copy = sample_member.borrowed_items
    external_copy.clear()  # mutating the copy should not affect internal state
    assert sample_member.borrowed_count == 1


def test_return_item_decreases_count(sample_member):
    book = CatalogItem("Test", "Author", 2020, "999")
    sample_member.borrow(book)
    sample_member.return_item(book)
    assert sample_member.borrowed_count == 0


def test_borrow_raises_at_max_limit(sample_member):
    for i in range(Member.MAX_BORROWED):
        sample_member.borrow(CatalogItem(f"Book {i}", "A", 2020, str(i)))
    with pytest.raises(PermissionError):
        sample_member.borrow(CatalogItem("One too many", "A", 2020, "99"))
