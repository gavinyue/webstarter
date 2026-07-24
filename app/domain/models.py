from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass(frozen=True, slots=True)
class Item:
    """Example domain entity. Replace with your real interview model.

    Frozen so reads hand out immutable snapshots; build a new one to "mutate".
    """

    id: UUID
    name: str
    created_at: datetime
