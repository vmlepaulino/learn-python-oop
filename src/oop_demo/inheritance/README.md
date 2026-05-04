# 02 — Inheritance: Reuse and Extension

## Concept

**Inheritance** lets a class (the child) acquire all attributes and methods of another class
(the parent), then add or override behaviour. It models **is-a** relationships.

## Key Python Features

### `super()`
Calls the parent class's version of a method. In `__init__` this is how you initialise
the parent's attributes before adding your own:

```python
class Book(CatalogItem):
    def __init__(self, title, author, year, isbn, pages, genre):
        super().__init__(title, author, year, isbn)  # delegate to CatalogItem
        self.pages = pages
        self.genre = genre
```

### Method overriding
Redefine a parent method to change or extend its behaviour:

```python
def summary(self) -> str:
    return f"{super().summary()} [{self.genre}, {self.pages} pages]"
    #          ^ still calls CatalogItem.summary()
```

### Multi-level inheritance
`AudioBook → Book → CatalogItem` — each level adds attributes.
`super()` walks the **MRO** (Method Resolution Order) so the full chain is called correctly.

### MRO — Method Resolution Order
Python uses the **C3 linearisation** algorithm to decide which class's method wins.
You can inspect it:

```python
AudioBook.__mro__
# (<class 'AudioBook'>, <class 'Book'>, <class 'CatalogItem'>, <class 'object'>)
```

## Hierarchy

```
CatalogItem
├── Book
│   └── AudioBook    ← multi-level
├── Magazine
└── DVD
```

## File

- [`media.py`](media.py) — `Book`, `Magazine`, `AudioBook`, `DVD`

## Tests

- [`tests/test_02_inheritance.py`](../../../tests/test_02_inheritance.py)

What is tested: `isinstance()` checks across the hierarchy, `super()` call chain,
method override output, MRO order assertion.
