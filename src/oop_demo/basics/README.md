# 01 — Basics: Classes and State

## Concept

A **class** is a blueprint. An **instance** is a concrete object created from that blueprint.
This module introduces the fundamental building blocks you need before any OOP concept can be understood.

## Key Python Features

### `__init__` — the constructor
Called automatically when you create an instance. Attaches **instance attributes** — data
that belongs to one specific object.

```python
item = CatalogItem("Dune", "Herbert", 1965, "978-0441013593")
item.title  # "Dune" — lives on this instance only
```

### Class variables vs instance attributes
A **class variable** is defined on the class body, shared by every instance until overridden.

```python
CatalogItem.library_name          # "Python Learning Library"
item_a.library_name               # same — reads from class
item_a.library_name = "Custom"    # now item_a has its own copy; class is unchanged
CatalogItem.library_name          # still "Python Learning Library"
```

### Instance methods
Regular functions defined on a class. The first argument (`self`) is the instance.

### `@classmethod` — alternative constructors
A classmethod receives the **class** (`cls`) instead of an instance. The canonical use case
is providing multiple ways to construct an object:

```python
item = CatalogItem.from_dict({"title": "1984", "author": "Orwell", "year": 1949, "isbn": "..."})
```

## File

- [`catalog_item.py`](catalog_item.py) — `CatalogItem` class

## Tests

- [`tests/test_01_basics.py`](../../../tests/test_01_basics.py)

What is tested: instance attribute storage, class variable sharing and shadowing,
`summary()` output, `is_recent()` with default and custom threshold, `from_dict()` classmethod.
