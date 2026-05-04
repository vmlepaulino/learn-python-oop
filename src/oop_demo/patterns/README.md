# 06 — Design Patterns: Putting It All Together

## Concept

Design patterns are reusable solutions to common structural problems.
This module covers three patterns that directly exercise the OOP concepts from earlier modules.

---

## Factory Pattern — `factory.py`

**Problem:** callers should not need to know which concrete class to instantiate.

**Solution:** a factory function/class centralises creation behind a simple interface.

```python
book = MediaFactory.create("book", title="Dune", author="Herbert", ...)
# caller never imports Book directly
```

**OOP concepts used:** `@staticmethod`, `@classmethod`, class registry dict,
Open/Closed Principle (extend via `register()` without modifying `create()`).

---

## Observer Pattern — `observer.py`

**Problem:** multiple parts of the system need to react to events, but the event source
should not know (or care) who is listening.

**Solution:** a Subject (the bus) maintains a list of Observers and notifies them all.

```python
bus = LibraryEventBus()
bus.subscribe(AuditLog())
bus.subscribe(OverdueNotifier())
bus.publish(BorrowEvent("M001", "isbn-001", "borrow"))
# both observers react independently
```

**OOP concepts used:** `ABC` + `@abstractmethod` for the Observer contract,
`@dataclass` for the value object, loose coupling, Single Responsibility.

---

## Repository Pattern — `repository.py`

**Problem:** business logic should not care whether data lives in memory, a SQL database,
or a file — but it still needs to store and retrieve objects.

**Solution:** an abstract repository defines the data-access interface;
concrete implementations provide the storage backend.

```python
repo: CatalogRepository = InMemoryCatalogRepository()  # swap for SQLRepository in prod
repo.add(book)
repo.search("clean")
```

**OOP concepts used:** ABC + abstract methods, Dependency Inversion Principle,
`__len__` dunder on the concrete class.

---

## Files

- [`factory.py`](factory.py) — `MediaFactory`
- [`observer.py`](observer.py) — `BorrowEvent`, `LibraryObserver`, `AuditLog`, `OverdueNotifier`, `LibraryEventBus`
- [`repository.py`](repository.py) — `CatalogRepository` (ABC), `InMemoryCatalogRepository`

## Tests

- [`tests/test_06_patterns.py`](../../../tests/test_06_patterns.py)

What is tested: factory type dispatch, case-insensitivity, unknown-type error,
custom type registration, observer notification, unsubscribe, return-event filtering,
repository CRUD operations, search by title/author, `len()` integration.
