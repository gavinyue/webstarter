from fastapi import FastAPI

from app.api.errors import register_error_handlers
from app.api.routes import router
from app.repositories.in_memory import InMemoryItemRepository
from app.services.item_service import ItemService


def create_app() -> FastAPI:
    """Application factory. Each call wires fresh singletons onto app.state,
    which keeps tests isolated. Add your own resources by extending the router,
    a service, and a repository — the pattern scales without touching main."""
    app = FastAPI(title="Web API Starter", version="0.1.0")

    app.state.item_service = ItemService(InMemoryItemRepository())

    register_error_handlers(app)
    app.include_router(router)
    return app


app = create_app()
