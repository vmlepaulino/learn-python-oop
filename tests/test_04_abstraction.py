"""
Module 04 — Abstraction
=======================
Tests for: ABC enforcement (cannot instantiate abstract class), Borrowable contract,
Searchable Protocol (structural/duck typing via runtime_checkable), and
multiple-inheritance combining ABC + concrete class.
"""

import pytest
from oop_demo.abstraction.borrowable_item import BorrowableBook
from oop_demo.abstraction.interfaces import Borrowable, Searchable


def test_borrowable_abc_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Borrowable()  # missing abstract method implementations


def test_borrowable_book_satisfies_borrowable_contract(borrowable_book):
    assert isinstance(borrowable_book, Borrowable)


def test_borrowable_book_satisfies_searchable_protocol(borrowable_book):
    # Searchable is a @runtime_checkable Protocol — no explicit inheritance required
    assert isinstance(borrowable_book, Searchable)


def test_item_starts_available(borrowable_book):
    assert borrowable_book.is_available is True


def test_borrow_makes_item_unavailable(borrowable_book):
    borrowable_book.borrow("M001")
    assert borrowable_book.is_available is False


def test_borrow_returns_true_on_success(borrowable_book):
    assert borrowable_book.borrow("M001") is True


def test_second_borrow_returns_false(borrowable_book):
    borrowable_book.borrow("M001")
    assert borrowable_book.borrow("M002") is False


def test_return_restores_availability(borrowable_book):
    borrowable_book.borrow("M001")
    borrowable_book.return_item("M001")
    assert borrowable_book.is_available is True


def test_wrong_member_cannot_return(borrowable_book):
    borrowable_book.borrow("M001")
    assert borrowable_book.return_item("M999") is False
    assert borrowable_book.is_available is False  # still borrowed


def test_search_matches_title_case_insensitive(borrowable_book):
    assert borrowable_book.matches("pragmatic")
    assert borrowable_book.matches("PRAGMATIC")
    assert borrowable_book.matches("Pragmatic Programmer")


def test_search_matches_author(borrowable_book):
    assert borrowable_book.matches("andy hunt")


def test_search_no_match(borrowable_book):
    assert not borrowable_book.matches("quantum physics")
