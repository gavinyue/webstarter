from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.exceptions import NotFound
from app.domain.models import Item
from app.repositories.in_memory import InMemoryItemRepository


class ItemService:
    """Use-case layer: business logic lives here, not in routes."""

    def __init__(self, repository: InMemoryItemRepository) -> None:
        self._repo = repository

    def create_item(self, name: str) -> Item:
        item = Item(id=uuid4(), name=name, created_at=datetime.now(timezone.utc))
        return self._repo.add(item)

    def get_item(self, item_id: UUID) -> Item:
        item = self._repo.get(item_id)
        if item is None:
            raise NotFound("Item", item_id)
        return item

    def list_items(self) -> list[Item]:
        return self._repo.list()
