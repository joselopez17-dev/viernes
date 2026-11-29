"""Punto de entrada de la API de VIERNES."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import router
from app.core.config import settings
from app.core.database import create_mongo_client


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Administra los recursos de MongoDB durante la vida de la API."""
    mongo_client = create_mongo_client()
    app.state.mongo_client = mongo_client

    try:
        yield
    finally:
        if mongo_client is not None:
            await mongo_client.close()


app = FastAPI(
    title=settings.app_name,
    description="Asistente personal modular e inteligente.",
    version="0.2.0",
    lifespan=lifespan,
)

app.include_router(router, prefix=settings.api_v1_prefix)


@app.get("/", tags=["Sistema"])
async def root() -> dict[str, str]:
    """Presentación básica del servicio."""
    return {
        "message": "VIERNES está en línea.",
        "docs": "/docs",
    }
