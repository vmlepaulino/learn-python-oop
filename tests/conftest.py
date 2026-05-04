import pytest
from oop_demo.basics.catalog_item import CatalogItem
from oop_demo.inheritance.media import Book, Magazine, AudioBook, DVD
from oop_demo.encapsulation.member import Member
from oop_demo.abstraction.borrowable_item import BorrowableBook


@pytest.fixture
def sample_book() -> Book:
    return Book("Clean Code", "Robert Martin", 2008, "978-0132350884", 431, "Software")


@pytest.fixture
def sample_magazine() -> Magazine:
    return Magazine("Nature", "Various", 2024, "978-0028-0836", 42, "Weekly")


@pytest.fixture
def sample_audiobook() -> AudioBook:
    return AudioBook(
        "Atomic Habits", "James Clear", 2018, "978-0735211292",
        320, "Self-Help", 480, "Louis Caipa",
    )


@pytest.fixture
def sample_dvd() -> DVD:
    return DVD("Inception", "Christopher Nolan", 2010, "978-0000000001", 148, "PG-13")


@pytest.fixture
def sample_member() -> Member:
    return Member("Alice", "M001")


@pytest.fixture
def borrowable_book() -> BorrowableBook:
    return BorrowableBook(
        "The Pragmatic Programmer", "Andy Hunt", 1999, "978-0201616224", 352, "Software"
    )
