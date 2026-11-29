"""Punto de entrada de la API de VIERNES."""

from fastapi import FastAPI

from app.api.routes import router
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    description="Asistente personal modular e inteligente.",
    version="0.1.0",
)

app.include_router(router, prefix=settings.api_v1_prefix)


@app.get("/", tags=["Sistema"])
async def root() -> dict[str, str]:
    """Presentación básica del servicio."""
    return {
        "message": "VIERNES está en línea.",
        "docs": "/docs",
    }
