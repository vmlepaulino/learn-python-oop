# 04 — Abstraction: Contracts and Protocols

## Concept

**Abstraction** hides implementation details behind a clear interface.
Python offers two distinct mechanisms:

1. **ABC (Abstract Base Classes)** — *nominal* typing: you must explicitly inherit
2. **Protocol** — *structural* typing: if it has the right shape, it qualifies (duck typing)

## Key Python Features

### `ABC` + `@abstractmethod`
Forces subclasses to implement specified methods before they can be instantiated.

```python
class Borrowable(ABC):
    @abstractmethod
    def borrow(self, member_id: str) -> bool: ...

Borrowable()  # TypeError: Can't instantiate abstract class
```

### `@abstractmethod` on `@property`
Enforce that subclasses expose a computed attribute, not just a method:

```python
@property
@abstractmethod
def is_available(self) -> bool: ...
```

### `Protocol` — structural duck typing
No inheritance needed. If an object has the required attributes and methods, it satisfies the Protocol:

```python
@runtime_checkable
class Searchable(Protocol):
    title: str
    author: str
    def matches(self, query: str) -> bool: ...

isinstance(borrowable_book, Searchable)  # True — even without inheriting Searchable
```

### Multiple inheritance with ABC
`BorrowableBook(Borrowable, Book)` satisfies both the abstract contract and the domain hierarchy.
Python's MRO ensures the right `__init__` is called without ambiguity.

## Files

- [`interfaces.py`](interfaces.py) — `Borrowable` ABC, `Searchable` Protocol
- [`borrowable_item.py`](borrowable_item.py) — `BorrowableBook` (concrete implementation)

## Tests

- [`tests/test_04_abstraction.py`](../../../tests/test_04_abstraction.py)

What is tested: ABC instantiation guard, nominal `isinstance` (Borrowable), structural
`isinstance` (Searchable Protocol), borrow/return state machine, wrong-member rejection,
case-insensitive search.
