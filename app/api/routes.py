from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import get_item_service
from app.schemas.items import CreateItemRequest, ItemResponse
from app.services.item_service import ItemService

router = APIRouter()


@router.get("/")
def health() -> dict:
    return {"status": "ok"}

@router.get("/health")
def health() -> dict:
    return {"status": "ok"}


@router.post("/items", response_model=ItemResponse, status_code=201)
def create_item(
    body: CreateItemRequest, service: ItemService = Depends(get_item_service)
) -> ItemResponse:
    return ItemResponse.model_validate(service.create_item(body.name))


@router.get("/items", response_model=list[ItemResponse])
def list_items(service: ItemService = Depends(get_item_service)) -> list[ItemResponse]:
    return [ItemResponse.model_validate(i) for i in service.list_items()]


@router.get("/items/{item_id}", response_model=ItemResponse)
def get_item(
    item_id: UUID, service: ItemService = Depends(get_item_service)
) -> ItemResponse:
    return ItemResponse.model_validate(service.get_item(item_id))
