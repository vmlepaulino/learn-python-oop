from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from oop_demo.basics.catalog_item import CatalogItem


class Member:
    """Library member with protected borrowed list and private financial data.

    Demonstrates:
    - _single_underscore: protected by convention — accessible to subclasses
    - __double_underscore: private — Python name-mangles to _Member__balance
    - @property: controlled read access without a public setter
    - Defensive copy on collection return to prevent external mutation
    """

    MAX_BORROWED = 5  # class constant

    def __init__(self, name: str, member_id: str, credit_limit: float = 50.0) -> None:
        self.name = name
        self.member_id = member_id
        self._borrowed_items: list[CatalogItem] = []  # protected
        self.__balance: float = 0.0                    # private
        self.__credit_limit: float = credit_limit      # private

    @property
    def balance(self) -> float:
        return self.__balance

    @property
    def borrowed_count(self) -> int:
        return len(self._borrowed_items)

    @property
    def borrowed_items(self) -> list[CatalogItem]:
        return list(self._borrowed_items)  # defensive copy — callers cannot mutate internal state

    def add_fine(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError(f"Fine must be positive, got {amount}")
        self.__balance += amount

    def pay_fine(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError(f"Payment must be positive, got {amount}")
        paid = min(amount, self.__balance)
        self.__balance -= paid
        return paid

    def can_borrow(self) -> bool:
        return self.__balance < self.__credit_limit and self.borrowed_count < self.MAX_BORROWED

    def borrow(self, item: CatalogItem) -> None:
        if not self.can_borrow():
            raise PermissionError(
                f"{self.name} cannot borrow: balance too high or borrow limit reached"
            )
        self._borrowed_items.append(item)

    def return_item(self, item: CatalogItem) -> None:
        self._borrowed_items.remove(item)
