from __future__ import annotations

from threading import RLock
from uuid import UUID

from app.domain.models import Item


class InMemoryItemRepository:
    """Thread-safe in-memory store. Swap for a DB-backed repo in production.

    All access goes through one lock scoped to the repository (never held across an
    HTTP request). Items are frozen, so reads cannot mutate internal state.
    """

    def __init__(self) -> None:
        self._lock = RLock()
        self._items: dict[UUID, Item] = {}

    def add(self, item: Item) -> Item:
        with self._lock:
            self._items[item.id] = item
            return item

    def get(self, item_id: UUID) -> Item | None:
        with self._lock:
            return self._items.get(item_id)

    def list(self) -> list[Item]:
        with self._lock:
            items = list(self._items.values())
        return sorted(items, key=lambda i: (i.created_at, str(i.id)))
