from dataclasses import dataclass, field


@dataclass
class DomainError(Exception):
    """Base error carrying a stable code + HTTP status for the error envelope."""

    code: str
    message: str
    status_code: int
    details: dict = field(default_factory=dict)


class NotFound(DomainError):
    def __init__(self, resource: str, resource_id) -> None:
        super().__init__(
            "NOT_FOUND",
            f"{resource} not found",
            404,
            {"id": str(resource_id)},
        )
