# 03 — Encapsulation: Information Hiding

## Concept

**Encapsulation** means bundling data with the methods that operate on it,
and controlling which parts of that data are visible to the outside world.
It protects internal state from accidental corruption.

## Key Python Features

### Naming conventions for visibility

| Name | Convention | Who can access |
|---|---|---|
| `self.name` | public | anyone |
| `self._balance` | protected (single underscore) | class + subclasses (by convention) |
| `self.__balance` | private (double underscore) | class only — Python **name-mangles** it |

Name mangling means `self.__balance` becomes `self._Member__balance` at the bytecode level.
It is a deterrent, not true security — but it prevents accidental override in subclasses.

```python
member.__balance          # AttributeError
member._Member__balance   # works but signals "you shouldn't"
```

### `@property` — controlled read access
Expose a computed or private value without a public setter:

```python
@property
def balance(self) -> float:
    return self.__balance   # read-only from outside
```

### Defensive copies
Returning `list(self._borrowed_items)` instead of `self._borrowed_items` ensures callers
cannot mutate internal state by holding a reference to the list:

```python
copy = member.borrowed_items
copy.clear()               # only affects the copy
member.borrowed_count      # still correct
```

## File

- [`member.py`](member.py) — `Member` class

## Tests

- [`tests/test_03_encapsulation.py`](../../../tests/test_03_encapsulation.py)

What is tested: private attribute inaccessibility, name-mangling access,
fine/payment logic, credit limit enforcement, defensive copy behaviour, borrow limit.
