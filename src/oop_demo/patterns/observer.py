from __future__ import annotations
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class BorrowEvent:
    """Value object carrying event data — immutable by convention."""
    member_id: str
    isbn: str
    action: str  # "borrow" | "return"
    timestamp: datetime = field(default_factory=datetime.now)


class LibraryObserver(ABC):
    """Observer contract — any interested party implements this."""

    @abstractmethod
    def on_event(self, event: BorrowEvent) -> None: ...


class AuditLog(LibraryObserver):
    """Concrete observer that records a human-readable audit trail."""

    def __init__(self) -> None:
        self._entries: list[str] = []

    def on_event(self, event: BorrowEvent) -> None:
        entry = (
            f"[{event.timestamp:%Y-%m-%d %H:%M}] "
            f"{event.member_id} {event.action}ed {event.isbn}"
        )
        self._entries.append(entry)

    @property
    def entries(self) -> list[str]:
        return list(self._entries)


class OverdueNotifier(LibraryObserver):
    """Concrete observer that queues reminder notifications on borrow events."""

    def __init__(self) -> None:
        self.notifications: list[str] = []

    def on_event(self, event: BorrowEvent) -> None:
        if event.action == "borrow":
            self.notifications.append(
                f"Reminder queued for {event.member_id} regarding {event.isbn}"
            )


class LibraryEventBus:
    """Subject in the Observer pattern.

    Demonstrates:
    - Loose coupling: the bus knows nothing about concrete observer types.
    - subscribe/unsubscribe at runtime without touching the bus implementation.
    - Single Responsibility: the bus only manages routing, not logic.
    """

    def __init__(self) -> None:
        self._observers: list[LibraryObserver] = []

    def subscribe(self, observer: LibraryObserver) -> None:
        self._observers.append(observer)

    def unsubscribe(self, observer: LibraryObserver) -> None:
        self._observers.remove(observer)

    def publish(self, event: BorrowEvent) -> None:
        for observer in self._observers:
            observer.on_event(event)
