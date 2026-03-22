from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_engine
from app.routers import settings as settings_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    engine = init_engine()
    try:
        yield
    finally:
        await engine.dispose()


app = FastAPI(
    title="User config API",
    description="Manage `config.value` entries for shared user (id = 0).",
    lifespan=lifespan,
)

app.include_router(settings_router.router)


@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    return {"status": "ok"}
