# 05 — Polymorphism: Python's Data Model

## Concept

**Polymorphism** means "many forms" — the same operation behaves differently depending on
the object it acts on. In Python this is expressed through **dunder (double-underscore) methods**
that hook into the language itself: `print()`, `==`, `<`, `len()`, `bool()`, sets, and dicts
all call specific dunders on your objects.

## Key Python Features

### `__str__` and `__repr__`

| Method | Called by | Audience |
|---|---|---|
| `__str__` | `print()`, `str()`, f-strings | End users |
| `__repr__` | REPL, `repr()`, logs, debuggers | Developers |

Rule of thumb: `repr` should look like valid constructor code.

### `__eq__` and `__hash__`
These two always come as a pair. If you define `__eq__`, Python sets `__hash__ = None`
(making the object unhashable) unless you also define `__hash__`:

```python
def __eq__(self, other):  return self.isbn == other.isbn
def __hash__(self):       return hash(self.isbn)  # consistent with __eq__
```

### `@total_ordering` + `__lt__`
Define only `__eq__` and `__lt__`; `functools.total_ordering` derives
`__le__`, `__gt__`, `__ge__` automatically:

```python
@total_ordering
class RichCatalogItem:
    def __lt__(self, other): return self.rating < other.rating
    # now <, <=, >, >= all work
```

### `__bool__`
Controls how your object behaves in an `if` statement or `bool()` call:

```python
item = RichCatalogItem(..., rating=0.0)
if not item:   # __bool__ returns False for unrated items
    print("no rating yet")
```

## File

- [`rich_item.py`](rich_item.py) — `RichCatalogItem`

## Tests

- [`tests/test_05_polymorphism.py`](../../../tests/test_05_polymorphism.py)

What is tested: `str()` / `repr()` output, equality by ISBN, ordering by rating,
`sorted()` on a list of items, `bool()` truthiness, set deduplication, dict-key usage.
